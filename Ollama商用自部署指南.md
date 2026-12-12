# Ollama 自部署 + 商用：完全实施手册

## 第 0 章 先搞清楚三件事

### 0.1 Ollama 是什么，不是什么

| 它是                               | 它不是                                            |
| ---------------------------------- | ------------------------------------------------- |
| 模型分发 + 本地运行的一体化工具    | 高并发推理引擎                                    |
| 拉模型、跑模型、管模型的最省事路径 | 多机集群调度系统                                  |
| 自带 HTTP 服务，够多数内部业务用   | 请求级动态批处理（continuous batching）的最优实现 |
| 对 GGUF 量化生态支持极好           | 只支持 GGUF（也支持 safetensors 导入）            |

**关键判断**：如果你要的是"自己跑起来、接到业务里、能商用"，Ollama 是最快的路。如果你要的是"几百 QPS 对外卖 token"，Ollama 会成为你的瓶颈，正确做法见附录 E。

### 0.2 三个必须自己回答的问题

1. **服务谁**：内部员工 / 自己的 SaaS 用户 / 客户私有化交付？三者的合规与架构完全不同。
2. **跑什么形状的负载**：聊天的（长上下文、低并发、重延迟）还是批处理的（短输出、高吞吐）。
3. **数据能不能出去**：如果"数据不出内网"是你的卖点，那你要做的是完整私有化，日志、模型、网关全部自持。

### 0.3 术语表（后面会反复用）

- **权重（weights）**：模型的数字文件。下载到磁盘就是几十 GB。
- **开放权重 vs 开源**：绝大多数"开源大模型"其实只是开放权重（可下载推理文件），没有训练代码与数据。商用看的是**权重许可证**，不是 GitHub 是否可见。
- **量化（quantization）**：把 fp16 权重压到 4bit/5bit 等，换显存换质量。Q4_K_M 是通用甜点。
- **上下文窗口（num_ctx）**：模型一次能看多少 token。**这是 Ollama 商用最大的坑**（见 5.4 与 8.2）。
- **KV Cache**：推理时缓存上下文中间结果，占显存，随并发数和上下文长度线性上升。
- **num_parallel**：同一个模型上并行处理的请求数。它和上下文是乘法关系。

---

## 第 1 章 商用 = 三个独立问题

很多人把"商用"理解成一个法律问题，其实它是三件事，任何一环没做就是隐患。

### 1.1 许可证问题（模型侧）

你要交付的不是"一个模型"，是"一份授权链条"。至少归档以下内容：

```
licenses/
├── ollama-LICENSE.txt          # Ollama 本体（MIT）
├── model-<name>-LICENSE.txt     # 从模型仓库下载的许可证原文
├── model-<name>-README.md       # 附带的使用限制说明
└── 内部审查记录.md              # 日期、审查人、结论、限制条款摘要
```

审查时只看四个点：

| 审查项         | 为什么重要                | 典型差异                |
| -------------- | ------------------------- | ----------------------- |
| 是否允许商用   | 学术许可模型能跑但不能卖  | 部分"研究用途"许可      |
| 是否要求署名   | 界面/文档必须出现指定字样 | 有些要求 "Built with X" |
| 用户规模门槛   | 超过阈值要单独授权        | 百万/月活级条款         |
| 是否允许再分发 | 给客户装、卖硬件时要看    | 有的禁止再分发权重      |

**操作原则**：只选 Apache 2.0 / MIT 这两类最干净的许可证做商用第一版。别的许可证不是不能用，是需要你多写一页风险记录。

### 1.2 责任问题（输出侧）

自部署 ≠ 免责。你要在用户协议里明确：

1. 模型输出可能存在错误，不构成专业建议（法律/医疗/财务）。
2. 你对输出的使用负责，服务方对生成内容的准确性不作担保。
3. 明确禁止用途清单（生成违法内容、冒充真人、欺诈等）。
4. 日志留存与删除策略（保留多久、谁能查、怎么删）。

### 1.3 数据问题（你自己的）

自部署的最大卖点是数据不出域——但如果你把请求日志默认写到云上，这个卖点就废了。

固定三条：
- 模型权重与服务同机，不出内网。
- 请求日志默认脱敏（只留 token 数、耗时、模型名），正文不入库或只存 7 天。
- 提供"删除我的数据"的可执行路径，而不是写在协议里。

---

## 第 2 章 硬件与容量：先算再买

### 2.1 显存占用的三段式

```
总显存 ≈ 权重显存 + KV Cache + 运行时开销(约 0.5~1GB)
```

**权重显存**

```
权重显存(GB) ≈ 参数量(十亿) × 每参比特数 / 8
```

例：32B 模型，Q4_K_M 大约 4.5~4.8 bit/参 → 32 × 4.7 / 8 ≈ 18.8GB。

**KV Cache（简化估算，MoE 模型还要乘上实际层数）**

```
KV(GB) ≈ 2 × 层数 × KV头数 × 头维度 × 上下文长度 × 元素字节 / 1e9
```

不想啃公式就用这条经验值：

| 上下文 | 7B/8B | 32B   | 70B   |
| ------ | ----- | ----- | ----- |
| 8K     | ~1GB  | ~3GB  | ~6GB  |
| 32K    | ~4GB  | ~12GB | ~24GB |
| 128K   | ~16GB | ~48GB | ~96GB |

（fp16 KV。把 `OLLAMA_KV_CACHE_TYPE` 设成 `q8_0` 可以砍掉近一半，质量损失很小，是**生产必开项**。）

### 2.2 显卡显存档位与能跑的模型

| 显存                 | 现实可用                | 说明                     |
| -------------------- | ----------------------- | ------------------------ |
| 8GB                  | 7B/8B Q4                | 入门，单人用             |
| 12~16GB              | 14B Q4，或 8B Q8        | 小团队内用               |
| 24GB（4090/3090）    | 32B Q4，或 14B 长上下文 | 性价比之王，**自建首选** |
| 48GB（A6000/2×4090） | 32B Q6/Q8，70B Q4 勉强  | 质量明显提升             |
| 80GB（A100/H100）    | 70B Q4 舒适，120B MoE   | 小规模对外服务           |
| 多卡 4×80GB          | 200B+ MoE               | 才谈得上"对外卖"         |

**别买超过你需求的卡。** 商用第一版，24GB 单卡 + 一个好模型，够撑起一个垂直场景产品。

### 2.3 并发容量速算

```
同时可用显存 = 总显存 - 权重 - 开销
单请求 KV   = 上下文长度对应的 KV
最大并发     = 同时可用显存 / 单请求 KV
```

例：24GB 卡跑 32B Q4（权重 19GB），剩 4GB，32K 上下文单请求 12GB → **并发 1，且跑不了 32K**。这就是很多人"Ollama 一压测就爆"的根因：不是软件差，是配置超了物理。

结论：**先定上下文，再定并发，最后选模型大小。** 顺序反了一定踩坑。

---

## 第 3 章 安装

### 3.1 Windows（你的机器是 win32，先看这节）

1. 下载 `OllamaSetup.exe` 安装，默认装到用户目录，不需要管理员权限。
2. 安装后托盘有图标，命令行 `ollama` 已可用（新开终端）。
3. 验证：

```powershell
ollama --version
ollama list
```

4. 关键点：Windows 版是**后台常驻**的，`ollama serve` 会提示端口已占用——这是正常的，服务已经在跑。要改配置就设用户环境变量再重启托盘程序。

```powershell
# 永久写用户环境变量（PowerShell）
[Environment]::SetEnvironmentVariable('OLLAMA_HOST','0.0.0.0:11434','User')
[Environment]::SetEnvironmentVariable('OLLAMA_KEEP_ALIVE','24h','User')
[Environment]::SetEnvironmentVariable('OLLAMA_NUM_PARALLEL','4','User')
[Environment]::SetEnvironmentVariable('OLLAMA_KV_CACHE_TYPE','q8_0','User')
# 改完在托盘右键退出，再启动 Ollama
```

5. 模型默认存 `C:\Users\<你>\.ollama\models`。**这个目录会吃掉几十上百 GB，建议早点搬到数据盘**：把 `OLLAMA_MODELS` 指向 `D:\ollama\models`，然后把原目录内容整体搬过去，再启动。

6. 防火墙：如果只想本机用，**不要**放行 11434；局域网给同事用才放行，且配合 IP 白名单。

> Windows 适合做开发验证和单人商用工具，不适合做对外的稳定服务（没有原生服务管理、重启后靠托盘、日志不好收）。对外服务请用 Linux。

### 3.2 Linux（生产推荐）

```bash
# 官方一键脚本
curl -fsSL https://ollama.com/install.sh | sh

# 验证
systemctl status ollama
ollama --version
curl http://127.0.0.1:11434
```

脚本会做三件事：装二进制到 `/usr/local/bin/`、建 `ollama` 用户、注册 systemd 服务并立即启动。文件位置：

```
/usr/local/bin/ollama
/etc/systemd/system/ollama.service
/usr/share/ollama/.ollama/models      # 默认模型目录
```

手动安装（离线/受限环境）：

```bash
curl -L https://ollama.com/download/ollama-linux-amd64.tgz -o ollama.tgz
sudo tar -C /usr -xzf ollama.tgz
ollama --version
```

如需 CUDA/ROCm 附加库，官方还提供 `ollama-linux-amd64-rocm.tgz` 与其内置 CUDA 版本；纯 CPU 环境也能跑，只是延迟不可接受。

### 3.3 macOS

下载 `.dmg` 拖入应用，或 `brew install ollama`（brew 版需要手动 `ollama serve`）。Apple Silicon 走 Metal，统一内存越大能跑的模型越大。适合个人开发，不适合对外服务。

### 3.4 Docker（交付给客户时最好用）

```bash
docker run -d --gpus=all \
  -v ollama:/root/.ollama \
  -p 127.0.0.1:11434:11434 \
  --name ollama \
  --restart unless-stopped \
  ollama/ollama
```

注意两点：
- `-p 127.0.0.1:...` 而不是 `-p 11434:...`，**默认不要暴露到公网**。
- 容器内需要 NVIDIA Container Toolkit，否则静默退回 CPU，你会觉得"怎么这么慢"。

容器内执行：

```bash
docker exec -it ollama ollama run <model>
docker exec -it ollama ollama list
```

完整编排见附录 B。

### 3.5 安装后立刻做的三件校验

```bash
# 1. 模型目录在哪、还有多少空间
du -sh ~/.ollama/models 2>/dev/null; df -h

# 2. 是否真的用上了 GPU（发起一次推理，看显卡占用）
ollama run <小模型> "hi" &
nvidia-smi        # 或 rocm-smi / Windows 任务管理器

# 3. 服务是否健康
curl -s http://127.0.0.1:11434/api/version
```

第 2 步最容易被跳过。**如果 nvidia-smi 里没有进程占显存，就是在用 CPU 推理**，速度会差 10~50 倍。

---

## 第 4 章 目录结构与数据资产

### 4.1 默认路径

| 平台    | 模型目录                                   | 二进制                           |
| ------- | ------------------------------------------ | -------------------------------- |
| Linux   | `/usr/share/ollama/.ollama/models`         | `/usr/local/bin/ollama`          |
| Windows | `C:\Users\<user>\.ollama\models`           | `%LOCALAPPDATA%\Programs\Ollama` |
| macOS   | `~/.ollama/models`                         | `/Applications/Ollama.app`       |
| Docker  | 容器内 `/root/.ollama/models`（挂 volume） | 镜像内                           |

`OLLAMA_MODELS` 可覆盖。**生产建议单独挂一块盘**给模型目录，因为：

1. 模型动辄几十 GB，和系统盘抢空间会出事故；
2. 升级/重装时不丢模型；
3. 备份和迁移就是搬目录。

```bash
sudo mkdir -p /data/ollama/models
sudo chown -R ollama:ollama /data/ollama
# 在 /etc/systemd/system/ollama.service.d/override.conf 里设 OLLAMA_MODELS
```

### 4.2 必须备份的资产

| 资产      | 路径                                    | 为什么                |
| --------- | --------------------------------------- | --------------------- |
| 模型 blob | `<models>/blobs`                        | 重建要重新下载几十 GB |
| 清单      | `<models>/manifests`                    | 记录你用的确切版本    |
| Modelfile | 你自己仓库                              | 你的"产品配方"        |
| 服务配置  | `/etc/systemd/system/ollama.service.d/` | 环境变量就是性能      |
| 网关配置  | `/etc/nginx/`                           | 鉴权限流              |

**版本锁定技巧**：`ollama pull <model>` 永远跟随 `latest` 标签，某天上游更新了，你的输出分布就变了。生产做法是：

```bash
ollama pull <model>
ollama cp <model> <model>-prod-2026-12-12    # 复制一份带日期
ollama run <model>-prod-2026-12-12
```

然后**只引用带日期的名字**。升级时新建一份，灰度对比后再切流量。这一招比任何 CI 规范都实用。

同时备份 blob 目录，能做到"不联网也恢复到昨天"。

---

## 第 5 章 环境变量全表

环境变量是 Ollama 的配置中心，没有配置文件。改完必须重启服务。

### 5.1 网络与安全

| 变量                  | 默认              | 生产建议              | 说明                                      |
| --------------------- | ----------------- | --------------------- | ----------------------------------------- |
| `OLLAMA_HOST`         | `127.0.0.1:11434` | 保持本机，前置 Nginx  | 绑定地址。**不要直接 `0.0.0.0` 暴露公网** |
| `OLLAMA_ORIGINS`      | 仅 localhost      | 按需加允许的前端域名  | 浏览器跨域调用才需要。服务端调用不需要    |
| `OLLAMA_MODELS`       | 见上表            | `/data/ollama/models` | 独立盘                                    |
| `OLLAMA_DEBUG`        | 关闭              | 排障时开，长期关      | 开日志量暴涨                              |
| `OLLAMA_LOAD_TIMEOUT` | 5m                | 冷启动大模型改 10~30m | 超时会杀掉加载                            |
| `OLLAMA_MAX_QUEUE`    | 512               | 按内存下调到 64~128   | 排队长度。太长会 OOM 前先卡死             |

### 5.2 性能（最值钱的一节）

| 变量                       | 默认   | 说明与建议                                                   |
| -------------------------- | ------ | ------------------------------------------------------------ |
| `OLLAMA_NUM_PARALLEL`      | 自动   | 同时处理的请求数。设 N 会让单请求上下文变成 `总上下文 / N`，**很多人设完发现回答变短就是这个**。24GB 单卡建议 1~2 |
| `OLLAMA_MAX_LOADED_MODELS` | 自动   | 同时驻留几个模型。1 就够；多模型混跑会互相挤显存             |
| `OLLAMA_KEEP_ALIVE`        | 5m     | 模型空闲多久卸载。生产设 `24h`，避免冷启动 20~60s 的首答     |
| `OLLAMA_FLASH_ATTENTION`   | 视版本 | 开。长上下文提速明显，显存也省                               |
| `OLLAMA_KV_CACHE_TYPE`     | `f16`  | 改 `q8_0`，KV 显存省近半，质量几乎无损。**强烈建议**         |
| `OLLAMA_CONTEXT_LENGTH`    | 视版本 | 新版可用它设全局默认上下文。老版只能靠 Modelfile             |
| `OLLAMA_LLM_LIBRARY`       | 自动   | 指定后端（cpu/cuda/rocm），多卡环境排障用                    |
| `CUDA_VISIBLE_DEVICES`     | 全部   | 多卡机器指定用哪几张                                         |
| `OLLAMA_NEW_ESTIMATOR`     | 视版本 | 显存估算开关。设了反而 OOM 就关掉                            |

> 上表默认值以 0.x 主流版本为准。**升级前先看 release notes**，这几个变量改过名。

### 5.3 网络监听示例

```bash
# 只在配置文件里写，不要写进 shell 历史
OLLAMA_HOST=127.0.0.1:11434 ollama serve
```

生产用 systemd drop-in（见 6.2），**不要**用 `nohup env ... ollama serve &` 这种起法，机器一重载就没了。

### 5.4 上下文这个坑，值得单独说

模型"支持 128K"不代表 Ollama 就会给你 128K。默认上下文常是 4096，超出的部分被**静默截断**——不报错，只是模型"看不见"你的长文档。表现是：

- 长文档问答答非所问；
- RAG 召回正常但回答缺失中间信息；
- 同一提示词在别家能对、在这里错。

**定位方法**：

```bash
curl -s http://127.0.0.1:11434/api/show -d '{"model":"<model>"}' | jq '.parameters, .model_info'
```

三处都要看：Modelfile 参数、运行时 `options.num_ctx`、客户端请求体。任何一层没设，都会被上一层覆盖。

**正确做法**：在 Modelfile 里显式写 `PARAMETER num_ctx 32768`，然后 `ollama create` 成你自己的模型名。业务代码里只引用这个名字，不靠请求体临时传参——因为总有某个客户端忘了传。

---

## 第 6 章 服务化

### 6.1 先确认版本与运行方式

```bash
ollama --version
systemctl status ollama        # 若由 systemd 托管
ps aux | grep ollama
```

如果 `systemctl status ollama` 不存在（自定义安装或 Docker 外的裸二进制），你需要自己造一个服务单元，见 6.4。

### 6.2 systemd 覆盖配置（不要改原单元文件）

原单元在 `/etc/systemd/system/ollama.service`，升级会被覆盖。正确做法是用 drop-in：

```bash
sudo mkdir -p /etc/systemd/system/ollama.service.d
sudo tee /etc/systemd/system/ollama.service.d/override.conf > /dev/null <<'EOF'
[Service]
Environment="OLLAMA_HOST=127.0.0.1:11434"
Environment="OLLAMA_MODELS=/data/ollama/models"
Environment="OLLAMA_KEEP_ALIVE=24h"
Environment="OLLAMA_NUM_PARALLEL=2"
Environment="OLLAMA_MAX_LOADED_MODELS=1"
Environment="OLLAMA_MAX_QUEUE=128"
Environment="OLLAMA_FLASH_ATTENTION=1"
Environment="OLLAMA_KV_CACHE_TYPE=q8_0"
Environment="OLLAMA_LOAD_TIMEOUT=30m"
Environment="OLLAMA_DEBUG="
Restart=always
RestartSec=5
LimitNOFILE=1048576
EOF

sudo systemctl daemon-reload
sudo systemctl restart ollama
sudo systemctl status ollama --no-pager
```

`Restart=always` + `RestartSec=5` 是稳定性的一半：OOM 被杀后 5 秒自动回来，业务侧只需重试。

### 6.3 权限：别用 root 跑

```bash
id ollama || sudo useradd -r -s /sbin/nologin -d /usr/share/ollama ollama
sudo chown -R ollama:ollama /data/ollama
```

在 drop-in 里补：

```ini
[Service]
User=ollama
Group=ollama
```

如果模型目录在别的盘，注意 SELinux：

```bash
sudo semanage fcontext -a -t ollama_var_lib_t "/data/ollama(/.*)?"
sudo restorecon -Rv /data/ollama
```

（Debian/Ubuntu 上可忽略这条，但 README 里该写。）

### 6.4 裸机手工服务单元

```ini
# /etc/systemd/system/ollama.service
[Unit]
Description=Ollama Service
After=network-online.target
Wants=network-online.target

[Service]
Type=exec
ExecStart=/usr/local/bin/ollama serve
User=ollama
Group=ollama
Restart=always
RestartSec=5
Environment="PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
Environment="OLLAMA_HOST=127.0.0.1:11434"
Environment="OLLAMA_MODELS=/data/ollama/models"
LimitNOFILE=1048576

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now ollama
```

`LimitNOFILE` 别忘。默认句柄数在高并发下会先撞墙，症状是"偶发连接被拒"。

### 6.5 Windows 做成服务（如果你坚持）

Ollama 的 Windows 版是托盘程序，不自带服务注册。三种做法，按推荐度：

1. **换 Linux 容器**（最推荐）：Windows 上用 Docker Desktop + WSL2 跑 ollama，`--restart unless-stopped` 就有了自愈。
2. **NSSM 注册**：把 `ollama.exe serve` 注册成 Windows 服务，注意配置工作目录和环境变量。
3. **任务计划程序**：开机运行，勾选"不管用户是否登录"，日志重定向到文件。

第 2、3 种都要额外处理"托盘退出后端口还在"的残留，不如 Docker 干净。

---

## 第 7 章 模型获取与版本锁定

### 7.1 拉取

```bash
ollama pull <model>:<tag>
```

不带 tag 等于 `:latest`，**生产禁止**。显式写量化标签，例如 `:q4_K_M`，让可复现性写在命令里。

国内网络下不来时：先挂代理到启动服务那一层（systemd `Environment="HTTPS_PROXY=..."`），再 `ollama pull`。不要在 shell 里 export 完就重启服务——服务进程读不到你的 shell 变量。

### 7.2 查看与核对

```bash
ollama list
ollama ps                      # 当前加载了哪些、占多少显存、还剩多久卸载
ollama show <model>            # 架构、参数量、量化、模板摘要
ollama show --modelfile <model>
ollama show --parameters <model>
ollama show --license <model>
```

首次上线前，用 `--license` 把许可证打印进你的归档目录：

```bash
ollama show --license <model> > licenses/model-$(date +%F)-LICENSE.txt
```

### 7.3 版本锁定的标准动作

```bash
# 1. 拉取
ollama pull <model>:<quant>
# 2. 复制成带日期的不可变名
ollama cp <model>:<quant> <model>-prod-YYYYMMDD
# 3. 写入 Modelfile 固化上下文与采样
ollama create <model>-prod-YYYYMMDD-ctx32k -f Modelfile.<model>
# 4. 业务只引用第 3 步的名字
# 5. 备份 blobs
sudo rsync -a --delete /data/ollama/models/ /backup/ollama-models-$(date +%F)/
```

第 5 步是唯一能保证"明天还能跑出今天结果"的手段。

### 7.4 磁盘账

一个 32B Q4 约 19GB，Q8 约 35GB。再加上多版本并存，一块 500GB 盘在半年内会被吃掉。做法：

```bash
ollama rm <不用的>
du -sh /data/ollama/models/blobs
# 孤儿 blob 清理：删除模型后 blobs 不会立即回收，重启服务后再看
```

如果要严格的引用计数清理，用 cron 定期核对 manifests 里的 digest 与 blobs 文件名，不匹配才删（附录 D 给了脚本）。

---

## 第 8 章 运行与交互细节

### 8.1 基本运行

```bash
ollama run <model>
```

首次会自动下载。进入交互后：

| 输入                             | 作用                                       |
| -------------------------------- | ------------------------------------------ |
| `/bye` 或 Ctrl+D                 | 退出                                       |
| `/clear`                         | 清空会话上下文（换话题时用，否则越来越慢） |
| `/set parameter temperature 0.2` | 本次会话改采样                             |
| `/show info`                     | 看当前参数                                 |
| `/show license`                  | 趁现场归档                                 |
| `/save <name>`                   | 把当前会话配置存成一个模型                 |
| `"""多行"""`                     | 多行输入                                   |

**注意 `/clear` 不只是清屏，它还释放了本轮 KV**。长聊之后变慢，先怀疑是上下文没清。

### 8.2 显式上下文与采样（生产命令行也别省）

```bash
ollama run <model> --verbose "用一句话说明什么是 KV Cache"
```

`--verbose` 会打印 prompt eval 与生成速度，这是**唯一不用写代码就能拿到的性能基线**。上线前记一组数：

```
prompt eval count / prompt eval duration  = 首答速度
eval count / eval duration                = 生成速度 tok/s
```

后面压测与扩容都以它为准。

### 8.3 退出但不卸载

默认空闲 5 分钟卸载。要让某个模型常驻（避免冷启动）：

```bash
curl -s http://127.0.0.1:11434/api/chat -d '{
  "model":"<model>",
  "messages":[{"role":"user","content":"keep alive"}],
  "stream":false,
  "keep_alive":"24h"
}'
```

`keep_alive` 直接写在请求里，比改环境变量更细粒度。

### 8.4 一个不看会亏的细节：多轮对话的模板

不同模型有不同对话模板（chat template）。模板错了，表现为"模型听不懂多轮上下文"或"输出格式混乱"。

```bash
ollama show --template <model>
```

如果输出是空的，说明该模型没有内置模板，Ollama 会走默认 `<|user|>...` 拼接。这时**不要侥幸**，要么换合规的 GGUF（带模板），要么在 Modelfile 里显式 `TEMPLATE`。这是自查清单里最容易漏的一条。

### 8.5 拷贝与派生

```bash
ollama cp <from> <to>                   # 只改名字，不复制权重（省盘）
ollama create <new> -f ./Modelfile      # 派生：新参数、新系统提示
ollama rm <model>
```

`cp` 是共享 blob 的，几十 GB 不会翻倍，可以放心做多套配置。

---

## 第 9 章 Modelfile：把配置变成资产

这是全篇最该慢读的一章。**Modelfile 是你的产品配方**，它决定了模型的行为、上下文、停止符。写在代码里是灾难。

### 9.1 完整语法

```dockerfile
# 1) 基础权重。可以是官方模型名，也可以是 GGUF 绝对路径
FROM <model>:<tag>
# 或
FROM /data/models/my-model-Q4_K_M.gguf

# 2) 系统提示：角色、边界、语言、拒答策略
SYSTEM """
你是一个企业内部的合同审阅助手。
- 只用中文回答
- 不确定时明确说"不确定"，禁止编造条款编号
- 不提供法律意见，只做条款比对
"""

# 3) 参数：决定质量与显存
PARAMETER num_ctx 32768          # 关键：不写就可能是 4096
PARAMETER temperature 0.2        # 抽取/审阅类要低
PARAMETER top_p 0.9
PARAMETER top_k 40
PARAMETER repeat_penalty 1.1
PARAMETER repeat_last_n 256
PARAMETER num_predict 1024       # 单次输出上限，控成本
PARAMETER seed 42                # 可复现
PARAMETER stop "<|im_end|>"
PARAMETER stop "\n\nHuman:"

# 4) 对话模板（多数官方模型已内置，派生时通常不要动）
# TEMPLATE """{{ .System }}\n{{ .Prompt }}"""

# 5) 模板里可替换的消息（很少用，但存在）
# MESSAGE user 你好
# MESSAGE assistant 你好，有什么可以帮你？

# 6) 适配器（LoRA）
# ADAPTER /data/adapters/my-lora.gguf

# 7) 许可证声明，跟着模型走
LICENSE """
Apache License 2.0 ...
"""
```

### 9.2 创建、检查、迭代

```bash
ollama create contract-review-v1 -f ./Modelfile.contract
ollama show --modelfile contract-review-v1 | head -40    # 核对是否写入
ollama run contract-review-v1 --verbose "这段合同的违约责任条款风险在哪"
```

改了 Modelfile 就 `create` 一个新名字（带版本号），**不要原地覆盖**。原地覆盖等于生产环境直接换模型，出问题无法回滚。

### 9.3 三套典型配方

**A. 抽取/分类（最省、最稳）**

```dockerfile
FROM <model>:q4_K_M
PARAMETER num_ctx 8192
PARAMETER temperature 0
PARAMETER top_p 0.1
PARAMETER num_predict 256
PARAMETER seed 42
SYSTEM """你是信息抽取器。只输出 JSON，不输出解释。字段：title, date, amount, parties。缺失填 null。"""
```

配套请求加 `"format":"json"`，输出能直接解析。

**B. 客服对话（要稳、要拒答）**

```dockerfile
FROM <model>:q4_K_M
PARAMETER num_ctx 16384
PARAMETER temperature 0.3
PARAMETER repeat_penalty 1.15
PARAMETER num_predict 512
PARAMETER stop "<|im_end|>"
SYSTEM """
你是 <公司> 的在线客服，只能依据给定资料回答。
资料中没有的内容，回复"这个问题我需要帮你转接人工客服"。
禁止承诺价格、退款时效与法律责任。
"""
```

**C. 长文分析（显存在燃烧）**

```dockerfile
FROM <model>:q4_K_M
PARAMETER num_ctx 65536
PARAMETER temperature 0.4
PARAMETER num_predict 2048
```

上线前用 `ollama ps` 看实际显存。不够就降回 32K 或换更小的模型——**不要靠重试掩盖 OOM**。

### 9.4 把 Modelfile 纳入版本管理

```
models/
├── contract-review/
│   ├── Modelfile
│   ├── LICENSE.txt
│   ├── CHANGELOG.md      # 每次 create 的记录
│   └── eval/
│       ├── cases.jsonl   # 20~50 条回归用例
│       └── run.py
└── ...
```

每次改配方，先跑 `eval/cases.jsonl`。没有回归集的调参就是赌博。20 条用例足够拦住 80% 的退化。

---

## 第 10 章 API 全解

默认监听 `http://127.0.0.1:11434`。

### 10.1 原生接口

| 方法   | 路径              | 用途                               |
| ------ | ----------------- | ---------------------------------- |
| GET    | `/`               | 存活检查，返回 `Ollama is running` |
| GET    | `/api/version`    | 版本                               |
| GET    | `/api/tags`       | 本地模型列表                       |
| GET    | `/api/ps`         | 已加载模型与卸载倒计时             |
| POST   | `/api/show`       | 模型详情（含参数、模板、能力）     |
| POST   | `/api/pull`       | 拉取（流式进度）                   |
| POST   | `/api/push`       | 推送                               |
| POST   | `/api/create`     | 从 Modelfile 创建                  |
| POST   | `/api/copy`       | 复制                               |
| DELETE | `/api/delete`     | 删除                               |
| POST   | `/api/generate`   | 单轮补全                           |
| POST   | `/api/chat`       | 多轮对话（**商用首选**）           |
| POST   | `/api/embed`      | 向量（新版）                       |
| POST   | `/api/embeddings` | 向量（旧版，兼容用）               |

### 10.2 `/api/chat` 请求体

```json
{
  "model": "contract-review-v1",
  "messages": [
    { "role": "system", "content": "（可覆盖 Modelfile 的 SYSTEM，慎用）" },
    { "role": "user", "content": "..." }
  ],
  "stream": true,
  "format": "json",
  "options": {
    "temperature": 0.2,
    "num_ctx": 32768,
    "num_predict": 512,
    "top_p": 0.9,
    "seed": 42,
    "stop": ["<|im_end|>"]
  },
  "keep_alive": "24h",
  "tools": []
}
```

字段要点：

- `model` 必填，且**用你自己的带版本名字**。
- `messages` 里允许 `system`，但它会覆盖 Modelfile 的 SYSTEM。产品逻辑不要这么写，容易被前端注入劫持人格。
- `stream: true` 默认。要一次性拿就显式 `false`。
- `format: "json"` 强制 JSON 输出（比在提示词里求它管用）。
- `options` 与 Modelfile 同名键会覆盖后者。**生产只在 Modelfile 设，请求体只传 num_ctx 上限保护**。
- `keep_alive`：`"10m"`、`0`（用完即卸）、`-1`（永不卸）。
- `tools`：模型支持工具调用时才有效，不同模型支持度差异大，别在文档里承诺。

响应结构（非流式）：

```json
{
  "model": "...",
  "created_at": "...",
  "message": { "role": "assistant", "content": "..." },
  "done": true,
  "total_duration": 1234567890,
  "load_duration": 0,
  "prompt_eval_count": 512,
  "prompt_eval_duration": 0,
  "eval_count": 256,
  "eval_duration": 0
}
```

**这四个数值就是你的计费依据**（纳秒）。不要用客户端计时，网络抖动会让你算错成本。

### 10.3 流式解析

每个 chunk 是一行独立 JSON，以 `\n` 分隔，不是标准 SSE（没有 `data:` 前缀）。最后一条 `done: true`。

```bash
curl -N http://127.0.0.1:11434/api/chat -d '{
  "model":"<model>",
  "messages":[{"role":"user","content":"用三句话解释什么是量化"}],
  "stream":true
}'
```

`-N` 必须加，否则 curl 会缓冲，看起来像"卡住不输出"。

### 10.4 OpenAI 兼容层

```bash
curl http://127.0.0.1:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-local-anything" \
  -d '{
    "model":"<model>",
    "messages":[{"role":"user","content":"hi"}],
    "stream":true,
    "temperature":0.2,
    "max_tokens":512
  }'
```

可用路径：`/v1/chat/completions`、`/v1/completions`、`/v1/models`、`/v1/embeddings`。

兼容层的价值：你的业务代码 90% 用的是 OpenAI SDK，改一个 `base_url` 就能跑，前期省下巨量改造成本。**但要注意**：

- `response_format: {"type":"json_schema"}` 这类高级参数支持不完全，宁可退回原生 `/api/chat`。
- 有些参数会被静默忽略，不要以为传了就生效。
- 计费字段在兼容层里被裁掉了（没有 `eval_count`）。要精准计量就用原生接口。

### 10.5 错误处理

| Dump                              | 含义                  | 处理                                             |
| --------------------------------- | --------------------- | ------------------------------------------------ |
| HTTP 404 `model not found`        | 名字/标签错，模型没拉 | 启动时预检 `/api/tags`                           |
| HTTP 500 且日志有 `out of memory` | 上下文×并发超过显存   | 降 num_ctx 或降 num_parallel，别只重试           |
| 连接被重置                        | 服务被杀 / 后端崩溃   | 客户端指数退避重试 2 次，服务端 `Restart=always` |
| 响应极慢且 GPU 空闲               | 退回了 CPU            | 查驱动与 `OLLAMA_LLM_LIBRARY`                    |
| 长文回答缺中段                    | 上下文被截断          | 见 5.4                                           |

**重试原则**：`4xx` 不重试，`5xx` 与连接错误重试，但最多 2 次且带抖动。Ollama 是单进程服务，大量并发重试会把队列塞满，反而更糟。

---

## 第 11 章 生产网关

Ollama **没有鉴权**。任何人拿到 11434 就能白嫖你的 GPU。所以对外必须：

```
客户端 → Nginx（TLS + 鉴权 + 限流） → 127.0.0.1:11434
```

### 11.1 完整 Nginx 配置

```nginx
# /etc/nginx/conf.d/llm.conf
upstream ollama_backend {
    server 127.0.0.1:11434;
    keepalive 32;
}

# 限流：按 IP 每秒 5 请求，突发 10
limit_req_zone $binary_remote_addr zone=llm_rps:10m rate=5r/s;
# 并发连接限制
limit_conn_zone $binary_remote_addr zone=llm_conn:10m;

server {
    listen 443 ssl;
    http2 on;
    server_name llm.example.com;

    ssl_certificate     /etc/letsencrypt/live/llm.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/llm.example.com/privkey.pem;
    ssl_protocols       TLSv1.2 TLSv1.3;

    client_max_body_size 2m;        # 别给 100m，避免被打
    client_body_timeout 30s;

    # 可选：只允许公司出口 IP
    # allow 203.0.113.0/24;
    # deny all;

    location / {
        # —— 流式必须的三项 ——
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_buffering off;
        proxy_cache off;
        chunked_transfer_encoding on;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;

        # —— 鉴权：把真实 token 校验交给 Nginx map，后端不暴露 ——
        proxy_set_header Authorization $http_authorization;
        if ($http_authorization !~ "^Bearer sk-([a-z0-9]{32})$") {
            return 401;
        }

        limit_req zone=llm_rps burst=10 nodelay;
        limit_conn llm_conn 5;

        proxy_connect_timeout 10s;
        proxy_send_timeout    600s;    # 长生成必须放大
        proxy_read_timeout    600s;

        proxy_pass http://ollama_backend;
    }

    # 健康检查：别把 / 暴露给监控外的系统
    location = /healthz {
        access_log off;
        proxy_pass http://ollama_backend/api/version;
    }
}
```

三个数字最容易配错：

- `proxy_read_timeout`：默认 60s。长文生成超过 60s 会被**静默切断**，日志里看不出来，用户只看到"回答突然没了"。设 600s。
- `proxy_buffering off`：不关，流式就变成"憋完一次性吐"，前端体验灾难。
- `client_max_body_size`：设小了长 prompt 直接 413。

### 11.2 更严谨的鉴权

Nginx 的 `if` 只适合挡粗。要真正做商业化密钥，用 `auth_request` 把校验转给一个小服务：

```nginx
location / {
    auth_request /_auth;
    auth_request_set $user_id $upstream_http_x_user_id;
    proxy_set_header X-User-Id $user_id;
    ...
}

location = /_auth {
    internal;
    proxy_pass http://127.0.0.1:8081/verify;
    proxy_pass_request_body off;
    proxy_set_header Content-Length "";
    proxy_set_header X-Original-URI $request_uri;
}
```

那个 `8081` 服务做：查密钥、扣额度、记审计。**计费和鉴权必须在同一处**，否则一定对不上账。

### 11.3 防滥用

1. 并发连接限制（`limit_conn`）——最重要的一个，防止单个用户把队列占满。
2. 请求体大小限制——挡住几 MB 的"提示词攻击"。
3. 按 IP 或按 token 的日配额——超额返回 `429`，不是排队。
4. 拒绝对 `latest` 模型的请求——避免用户绕过你的版本策略。
5. 关掉 `/api/delete`、`/api/create`、`/api/pull` 的对外可达——这些是运维接口，暴露等于把服务器交出去。

第一个**必须做**，否则一个人发 100 个并发，你的所有真实用户都在排队。

---

## 第 12 章 并发、排队与吞吐

### 12.1 三者的关系

```
num_parallel = 同一模型上同时"在算"的请求数
OLLAMA_MAX_QUEUE = 多出来的请求排队，超过直接拒
单请求上下文 = 模型上下文 / num_parallel（显存切片）
```

所以：**`num_parallel` 加一倍，单请求能用的上下文就少一半**。不知道这条的人设完 4 并行，发现回答质量下降，归因到"模型不行"。

### 12.2 该设多少

| 场景             | num_parallel | num_ctx | keep_alive |
| ---------------- | ------------ | ------- | ---------- |
| 内部工具，人少   | 2            | 32K     | 24h        |
| 对外 API，小流量 | 1~2          | 32K     | 24h        |
| 长文档分析       | 1            | 64K+    | 24h        |
| 批处理抽取       | 2~4          | 8K      | 24h        |

原则：**公网不限速的产品不要把 num_parallel 调高**。单并发 + 队列 + 网关限流，比多并发但每个都慢要体面。

### 12.3 压测脚本（不要用 ab）

```bash
#!/usr/bin/env bash
# bench.sh — 并发 N，每次 M 个请求
N=${1:-4}; M=${2:-5}
MODEL=${3:-"<model>"}
PROMPT="用 100 字说明什么是 KV Cache"

start=$(date +%s%N)
for i in $(seq 1 "$N"); do
  for j in $(seq 1 "$M"); do
    curl -s -o /dev/null -w "%{http_code} %{time_total}\n" \
      http://127.0.0.1:11434/api/chat -d "{
        \"model\":\"$MODEL\",
        \"messages\":[{\"role\":\"user\",\"content\":\"$PROMPT\"}],
        \"stream\":false,
        \"keep_alive\":\"24h\",
        \"options\":{\"num_predict\":256}
      }" &
  done
done
wait
end=$(date +%s%N)
echo "总耗时 $(( (end-start)/1000000 )) ms"
```

同时开另一个终端：

```bash
watch -n1 'nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv'
ollama ps
```

看三件事：

1. GPU 利用率是否接近 100%（不是，说明瓶颈在别处）。
2. 显存是否贴顶（贴顶就有 OOM 风险）。
3. `ollama ps` 里的 `UNTIL` 是否在变（在变说明模型被反复加载卸载，是性能灾难）。

### 12.4 关于"要不要排队"

Ollama 的队列是隐式的，满了就慢，很满就报错。商业产品要**显式反馈**：

- 请求进来先查网关配额；
- 超额直接 `429` + `Retry-After`；
- 不要让用户等 3 分钟然后超时。

这比"换个更快的引擎"对体验影响更大。

---

## 第 13 章 监控与故障

### 13.1 必看的四个指标

| 指标       | 来源                              | 健康值                   |
| ---------- | --------------------------------- | ------------------------ |
| 服务存活   | `GET /`                           | 200                      |
| 模型已加载 | `/api/ps` 非空                    | 生产应常驻               |
| 生成速度   | 响应的 `eval_count/eval_duration` | 与基线一致（波动 < 20%） |
| 首答延迟   | `prompt_eval_duration`            | 与基线一致               |

`eval_count/eval_duration` 是最诚实的指标。它突然掉一半，要么是并发打满，要么是热降频，要么是退回 CPU。

### 13.2 日志

```bash
journalctl -u ollama -f
journalctl -u ollama --since "1 hour ago" | grep -iE "error|oom|panic"
sysctl vm.oom_kill   # 或 dmesg -T | grep -i oom
```

常见日志含义：

| 关键字                                | 含义                               |
| ------------------------------------- | ---------------------------------- |
| `model not found`                     | 名字错 / 没拉                      |
| `out of memory`                       | 显存超了                           |
| `llama runner process has terminated` | 后端崩溃，通常紧跟 OOM             |
| `request canceled`                    | 客户端断开，服务端会继续算一小会儿 |

最后一条要重视：**用户关页面不等于 GPU 停下来**。Ollama 会尝试取消，但长 prompt 的前段计算不可中断。这就是为什么要前置限流。

### 13.3 显存慢泄漏的排查

跑 24 小时，`nvidia-smi` 显存持续上涨 → 通常是：

1. 多次创建/删除模型，旧进程没退干净：`ps aux | grep ollama`；
2. `keep_alive` 设置为 `-1` 且频繁切换模型，`OLLAMA_MAX_LOADED_MODELS` 又大于 1；
3. 请求里传了超大 `num_ctx`，每次重建 KV。

缓释办法：定时（例如每天 4:00）`systemctl restart ollama`，在前端做健康检查与优雅排空。这是运维常规手段，不丢人。

### 13.4 灰度与回滚

```
             ┌── <model>-prod-20261201  :80% 流量
客户端 → 网关
             └── <model>-prod-20261212  :20% 流量
```

Ollama 单进程同时加载两个模型会爆显存（`OLLAMA_MAX_LOADED_MODELS=1` 时更会频繁换入换出）。所以：

- **小模型**：同机双模型，网关按权重分流，可行；
- **大模型**：两台机器，各自跑一个版本，网关分流。

别在同机硬做灰度，换 30 分钟加载会让你以为服务挂了。

---

## 第 14 章 成本核算

自部署不是免费，是**把你从按 token 付费，变成按小时付固定成本**。

### 14.1 每小时成本

```
每小时成本 = (硬件价格 / 折旧小时数) + 电费 + 带宽/机柜
```

例：一张 2 万元的卡，3 年折旧（约 26280 小时）：

```
20000 / 26280 ≈ 0.76 元/小时
电费：0.45kW × 0.6 元/度 ≈ 0.27 元/小时
合计 ≈ 1.03 元/小时
```

只要这小时里有 1 个付费用户，账就算得过来。反之，闲置就是纯亏。

### 14.2 单 token 成本

用响应里的纳秒字段自己算，别估：

```python
tok_per_s = (eval_count / (eval_duration / 1e9))
cost_per_token = (hourly_cost / 3600) / tok_per_s
```

一个 4090 跑 32B Q4 大概 25~40 tok/s，按 1.03 元/小时算，**每百万 token 约 7~11 元**。这就是你的成本底线，定价低于它就是在烧钱。

### 14.3 三个反直觉的结论

1. **长上下文不贵，贵在它降速**。同样的卡，32K 上下文的首答延迟可能是 8K 的 3 倍。
2. **输出比输入贵**。输入是一次前向，输出是逐 token 前向，比例常是 1:10 以上。
3. **空闲比满载贵**。利用率 20% 时，单位 token 成本是满载的 5 倍。所以要么接内部需求填满，要么按需启停。

---

## 第 15 章 商用合规

### 15.1 上线前必须落地的四份文件

1. **模型许可证归档**（`ollama show --license` 的输出 + 原始仓库链接 + 审查结论）。
2. **用户协议**（含免责、禁止用途、输出责任划分、数据条款）。
3. **隐私政策**（日志保留多久、存什么、谁能访问、删除方式）。
4. **内部安全说明**（谁能登服务器、密钥怎么轮换、备份怎么加密）。

没有这四份，谈"商用"是裸奔。

### 15.2 三类要特别小心的许可证

| 情形                            | 风险                            |
| ------------------------------- | ------------------------------- |
| 研究/非商用许可                 | 直接违法使用                    |
| 带 MAU 门槛（百万级用户）的许可 | 增长即违约，很隐蔽              |
| 要求署名或 UI 展示指定字样      | 漏了就是违反条款                |
| 禁止再分发权重                  | 私有化交付时把权重给客户 = 违约 |

**做法**：把每个模型的许可证关键条款摘成 3 行放内部 wiki，新人接手也能看到。

### 15.3 输出侧

- 不要承诺生成内容的准确性，尤其涉及金额/法条/医疗。
- 不要默认开启"训练用你的对话"——自部署本来没有，但你的日志可能被拿去微调，要在协议里写清。
- 提供内容投诉入口（备案/平台要求）。
- 涉及未成年人场景加过滤。

### 15.4 运维合规

- 公网暴露 11434 = 重大事故。永远 `127.0.0.1`。
- 密钥放 Nginx / 网关服务，不放前端。
- 备份加密，尤其是含客户数据的日志。
- 记录模型变更时间线（谁在什么时候换了哪个权重），出事能说清。

---

## 第 16 章 上线检查表

照着勾，一条不落。

### 安装与硬件

- [ ] `ollama --version` 记录在案
- [ ] `nvidia-smi` 能看到 GPU，且推理时显存有占用（**不是 CPU**）
- [ ] 模型目录在独立盘，`OLLAMA_MODELS` 已生效
- [ ] 磁盘剩余 > 模型体积 × 3（下载、解压、缓存）
- [ ] 服务由 systemd / Docker 托管，`Restart=always`
- [ ] `LimitNOFILE` 已放大到 1048576
- [ ] 用非 root 的 `ollama` 用户运行

### 配置

- [ ] `num_ctx` 在 Modelfile 里显式写死，不用默认 4096
- [ ] `OLLAMA_KEEP_ALIVE=24h`，冷启动已消除
- [ ] `OLLAMA_KV_CACHE_TYPE=q8_0`，显存已省
- [ ] `OLLAMA_FLASH_ATTENTION=1`
- [ ] `num_parallel` × `num_ctx` 的总量 < 显存
- [ ] `OLLAMA_MAX_QUEUE` 已按内存下调
- [ ] `OLLAMA_DEBUG` 关闭

### 模型

- [ ] 生产用带日期/版本的名字，**不引用 `latest`**
- [ ] blobs 已备份
- [ ] `ollama show --license` 已归档
- [ ] 对话模板非空（`--template` 有输出）
- [ ] 20 条以上回归用例，换模型前后各跑一次
- [ ] 换模型的回滚路径已演练过一次

### 网络

- [ ] 只监听 `127.0.0.1`
- [ ] 前置 Nginx，TLS 有效
- [ ] Bearer 鉴权生效（无 token 返回 401）
- [ ] `limit_req` 与 `limit_conn` 生效（并发打满返回 429）
- [ ] `proxy_buffering off`，流式正常
- [ ] `proxy_read_timeout ≥ 600s`
- [ ] 禁用对外 `/api/pull`、`/api/create`、`/api/delete`
- [ ] 防火墙未放行 11434

### 观测

- [ ] `/` 健康检查接入监控
- [ ] 每请求记录：model、user、prompt_tokens、completion_tokens、耗时、状态
- [ ] 日志脱敏（不留 prompt 正文，或只留 7 天）
- [ ] 生成速度基线已记录（用于告警）
- [ ] OOM 告警（`dmesg` / journal）

### 合规

- [ ] 四份文件齐备
- [ ] 许可证矩阵已写入内部 wiki
- [ ] 用户协议含输出免责与禁止用途
- [ ] 数据删除路径可执行（不是写在纸上）
- [ ] 密钥轮换流程

### 压测

- [ ] 并发 1 / 2 / 4 各测一轮，记录 P50 P95
- [ ] 长请求（>300s）不被网关切断
- [ ] 杀进程测试：`kill -9` 后 10 秒内恢复
- [ ] 连续 24 小时显存无持续上涨

---

## 附录 A 完整配置

**`/etc/systemd/system/ollama.service.d/override.conf`**

```ini
[Service]
Environment="OLLAMA_HOST=127.0.0.1:11434"
Environment="OLLAMA_MODELS=/data/ollama/models"
Environment="OLLAMA_KEEP_ALIVE=24h"
Environment="OLLAMA_NUM_PARALLEL=2"
Environment="OLLAMA_MAX_LOADED_MODELS=1"
Environment="OLLAMA_MAX_QUEUE=128"
Environment="OLLAMA_FLASH_ATTENTION=1"
Environment="OLLAMA_KV_CACHE_TYPE=q8_0"
Environment="OLLAMA_LOAD_TIMEOUT=30m"
Environment="OLLAMA_DEBUG="
Environment="CUDA_VISIBLE_DEVICES=0"
User=ollama
Group=ollama
Restart=always
RestartSec=5
LimitNOFILE=1048576
LimitMEMLOCK=infinity
```

应用：

```bash
sudo systemctl daemon-reload
sudo systemctl restart ollama
sudo systemctl status ollama --no-pager
curl -s http://127.0.0.1:11434/api/ps | jq
```

**`Modelfile`（可复制的起点）**

```dockerfile
FROM <model>:q4_K_M

PARAMETER num_ctx 32768
PARAMETER temperature 0.25
PARAMETER top_p 0.9
PARAMETER top_k 40
PARAMETER repeat_penalty 1.1
PARAMETER repeat_last_n 256
PARAMETER num_predict 1024
PARAMETER seed 42
PARAMETER stop "<|im_end|>"

SYSTEM """
你是企业内部的 AI 助手。
规则：
1. 只依据用户提供的信息回答，不引入外部事实。
2. 不确定时明确说"我不确定"，禁止编造数字、条款、引用。
3. 用简洁的中文作答，先给结论再给理由。
4. 不提供法律、医疗、投资的专业意见，只做信息整理。
"""
```

```bash
ollama create internal-assistant-v1 -f Modelfile
ollama run internal-assistant-v1 --verbose "测试：我们合同里约定的违约上限是多少？"
```

---

## 附录 B docker-compose

```yaml
version: "3.9"

services:
  ollama:
    image: ollama/ollama:latest
    container_name: ollama
    restart: unless-stopped
    ports:
      - "127.0.0.1:11434:11434"     # 只给本机，前面挂 Nginx
    volumes:
      - /data/ollama:/root/.ollama
    environment:
      - OLLAMA_KEEP_ALIVE=24h
      - OLLAMA_NUM_PARALLEL=2
      - OLLAMA_MAX_LOADED_MODELS=1
      - OLLAMA_KV_CACHE_TYPE=q8_0
      - OLLAMA_FLASH_ATTENTION=1
      - OLLAMA_MAX_QUEUE=128
      - OLLAMA_LOAD_TIMEOUT=30m
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]
    healthcheck:
      test: ["CMD-SHELL", "ollama list > /dev/null 2>&1 || exit 1"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 60s
    logging:
      driver: json-file
      options:
        max-size: "50m"
        max-file: "3"
```

```bash
docker compose up -d
docker compose exec ollama ollama pull <model>:q4_K_M
docker compose exec ollama ollama ps
docker compose logs -f --tail=100
```

三点提醒：

- `OLLAMA_HOST` 在容器里**不需要**设成 `0.0.0.0`，镜像默认就监听全网卡（容器内）。
- GPU 段写错不会报错，只会变慢。`docker compose exec ollama nvidia-smi` 验证。
- 别用 `:latest` 镜像做生产，固定 digest：`image: ollama/ollama@sha256:...`。

---

## 附录 C Python 客户端

```python
# llm_client.py
import os, json, time, random
import requests

BASE = os.getenv("OLLAMA_BASE", "http://127.0.0.1:11434")
MODEL = os.getenv("OLLAMA_MODEL", "internal-assistant-v1:M2")  # 用你 create 出来的名字
TIMEOUT = (10, 600)   # (连接, 读取)

def chat_once(prompt: str, *, system: str | None = None, num_ctx: int = 32768,
              num_predict: int = 1024, retries: int = 2) -> dict:
    msgs = []
    if system:
        msgs.append({"role": "system", "content": system})
    msgs.append({"role": "user", "content": prompt})

    payload = {
        "model": MODEL,
        "messages": msgs,
        "stream": False,
        "keep_alive": "24h",
        "options": {"num_ctx": num_ctx, "num_predict": num_predict},
    }

    last = None
    for attempt in range(retries + 1):
        try:
            r = requests.post(f"{BASE}/api/chat", json=payload, timeout=TIMEOUT)
            if r.status_code == 200:
                return r.json()
            # 4xx 不重试
            if 400 <= r.status_code < 500:
                raise RuntimeError(f"client error {r.status_code}: {r.text[:200]}")
            last = RuntimeError(f"server {r.status_code}: {r.text[:200]}")
        except (requests.ConnectionError, requests.Timeout) as e:
            last = e
        if attempt < retries:
            time.sleep(0.5 * (2 ** attempt) + random.uniform(0, 0.3))
    raise last

def chat_stream(prompt: str, *, num_ctx: int = 32768, num_predict: int = 1024):
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": True,
        "keep_alive": "24h",
        "options": {"num_ctx": num_ctx, "num_predict": num_predict},
    }
    with requests.post(f"{BASE}/api/chat", json=payload, stream=True,
                       timeout=TIMEOUT) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            obj = json.loads(line)          # 每行是独立 JSON，不是 SSE
            if chunk := obj.get("message", {}).get("content"):
                yield chunk
            if obj.get("done"):
                # 这里能拿到 eval_count 等，务必记账
                yield {"__stats__": {
                    "prompt_tokens": obj.get("prompt_eval_count"),
                    "completion_tokens": obj.get("eval_count"),
                    "eval_dur_ns": obj.get("eval_duration"),
                }}
                break

if __name__ == "__main__":
    out = chat_once("我们合同里约定的违约上限是多少？")
    total = out.get("eval_count", 0) + out.get("prompt_eval_count", 0)
    print(out["message"]["content"])
    print(f"[billable_tokens={total} ms={out.get('total_duration', 0)/1e6:.0f}]")
```

四条实践建议：

1. **超时分开设**：连接 10s 很够，读取要 600s。合成一个 60s 是上线后最常见的静默 bug。
2. **不要重试 4xx**。模型名错了，重试 100 次也还是错。
3. **记账只用服务端返回的数值**。客户端计时会被网络和网关抹平。
4. **流式解析不要用 SSE 库**。Ollama 是逐行 JSON，用 `iter_lines`。

---

## 附录 D 运维脚本

**D.1 健康检查 + 自愈**

```bash
#!/usr/bin/env bash
# /usr/local/bin/ollama-healthcheck.sh
set -u
URL="http://127.0.0.1:11434/api/version"

if ! curl -sf --max-time 5 "$URL" > /dev/null; then
  echo "$(date -Is) healthcheck FAILED"
  systemctl restart ollama
  sleep 20
  curl -sf --max-time 5 "$URL" > /dev/null || echo "$(date -Is) restart FAILED"
  exit 1
fi
echo "$(date -Is) ok"
```

```cron
* * * * * /usr/local/bin/ollama-healthcheck.sh >> /var/log/ollama-health.log 2>&1
```

**D.2 孤儿 blob 清理（先 dry-run）**

```bash
#!/usr/bin/env bash
MODELS_DIR="${OLLAMA_MODELS:-/usr/share/ollama/.ollama/models}"
cd "$MODELS_DIR" || exit 1

# 收集 manifests 引用到的 digest
find manifests -type f -print0 \
  | xargs -0 jq -r '.layers[].digest' 2>/dev/null \
  | sed 's/sha256://' | sort -u > /tmp/used.blobs

# 收集 blobs 里的文件名
find blobs -maxdepth 1 -type f -printf '%f\n' \
  | sed 's/sha256-//' | sort -u > /tmp/all.blobs

comm -23 /tmp/all.blobs /tmp/used.blobs > /tmp/orphan.blobs
echo "孤儿 blob 数：$(wc -l < /tmp/orphan.blobs)"
echo "可回收：$(du -shc blobs/* 2>/dev/null | tail -1)"

# 确认无误后再删
# while read -r b; do :; done < /tmp/orphan.blobs
```

先跑一个月，看数字稳定再删。这类脚本最容易在手滑时误删，务必先 `--dry-run` 逻辑。

**D.3 每日基线**

```bash
#!/usr/bin/env bash
# 记录一次即时性能，形成趋势
MODEL="${1:-internal-assistant-v1}"
curl -s -o /dev/null -w "http=%{http_code} total=%{time_total}\n" \
  http://127.0.0.1:11434/api/chat -d "{
    \"model\":\"$MODEL\",
    \"messages\":[{\"role\":\"user\",\"content\":\"写 50 字说明 KV Cache\"}],
    \"stream\":false,
    \"keep_alive\":\"24h\",
    \"options\":{\"num_predict\":128}
  }"
nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader
```

---

## 附录 E 何时该换掉 Ollama

不是"Ollama 不行"，是**它的设计目标不是高吞吐**。出现以下信号之一，就该评估迁移：

| 信号                  | 阈值（经验）      | 说明                       |
| --------------------- | ----------------- | -------------------------- |
| 排队时间              | P95 > 30s         | 说明并发不足               |
| GPU 利用率            | 长期 < 40% 但排队 | 调度效率问题，不是显存问题 |
| 需要多机              | 单机撑不住        | Ollama 无集群              |
| 需要多租户隔离        | 同机多模型        | 会互相挤显存               |
| 需要 token 级流控     | —                 | 只能靠网关                 |
| 需要投机解码/前缀缓存 | —                 | 特性不对齐                 |

迁移方向按顺序考虑：

1. **vLLM / SGLang**：真正的连续批处理与 PagedAttention，吞吐能高 5~20 倍，代价是要接 OpenAI 接口自己写一套（不难，但要改）。
2. **llama.cpp 直接调 server**：Ollama 底层就是它，去掉一层壳，控制更细。
3. **商业推理服务**：如果你的卖点是应用而不是"自部署"，别在推理上耗时间。

**理性的路径**是：Ollama 做第一版上线（省 2 周），把请求/响应抽象成统一客户端（附录 C 那层），等真的排队了再换引擎——此时业务代码一行不用改。

所以，**先让业务跑起来，再谈性能**。你现在要做的，是第 3 章到第 11 章，不是第 12 章的优化。

---

## 收尾：一条最短的上线路径

```bash
# 1. 装（Linux）
curl -fsSL https://ollama.com/install.sh | sh

# 2. 移模型目录到数据盘，改配置（附录 A）
# 3. 拉模型，只拉带量化的
ollama pull <model>:q4_K_M

# 4. 固化配方：num_ctx 必须写
vim Modelfile && ollama create <name>-v1 -f Modelfile

# 5. 验证真的在用 GPU
ollama run <name>-v1 --verbose "hi"

# 6. 前置 Nginx，127.0.0.1 不出网
# 7. 跑 20 条用例，记基线
# 8. 备份 blobs + 归档 license
# 9. 过第 16 章检查表
# 10. 再谈并发与换引擎
```

第 4 步和第 5 步是分水岭。跳过它们的人，会在三个月后遇到"回答总是缺一段"和"怎么这么慢"两个问题，然后把责任归给 Ollama。其实只是没写 `num_ctx`，和没装对驱动。