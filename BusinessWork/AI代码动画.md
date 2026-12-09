# AI 代码动画 · 生产级教学手册

> 一份可以直接开录的课程体系。
> 从「一张图」到「一条片」到「一个能批量出货的产品」，全部用代码完成。
>

---

## 序 · 这套东西到底在做什么

先说结论，避免你花三个月走弯路：

**代码动画 = 用编程语言描述视觉，再用渲染器把它变成视频。**

它和 AE / 剪映的根本差别不在"能不能做"，而在**可复用性**：

| | AE / 剪映 | 代码动画 |
|---|---|---|
| 改一个字 | 手动找图层、重排、重新导出 | 改一行字符串，跑命令 |
| 做 100 条 | 复制工程、逐个改，人在里面耗死 | 一个循环，10 分钟出完 |
| 版本管理 | 二进制工程文件，没法 diff | 纯文本，Git 可追溯 |
| 参数化 | 基本没有 | 天生就是函数 |
| AI 能不能接手 | 不能 | 能（LLM 最会写 HTML/JS） |

**所以这个赛道的真正卖点不是"炫"，是"批量"。**

一个人做自媒体，最大的瓶颈是产能。代码动画把产能从"一天一条"拉到"一小时一百条"，这就是护城河。

而你要做百万网红，光有产能不够——**观众要看的不是你的成品，是"你怎么做到的"**。所以这个题材天生适合做教学号：每做一条片子，就是一期视频；每讲一个技术点，就多一个粉丝入口。

**这是内容飞轮里最省力的那一环：你的生产过程本身就是内容。**

---

# 第一部分 · 认知与定位

## 1.1 代码动画的四种形态

先分清你要做哪一种，因为技术栈完全不同：

**① 视觉大片型**（Three.js + Shader + Blender）
- 3D 场景、材质、粒子、流体
- 制作周期 3–7 天/条
- 传播力最强，但产能最低
- 典型：产品发布视频、概念片、科幻视觉

**② 数据/信息型**（HTML + GSAP + Canvas）
- 图表动画、排行榜、数据可视化
- 制作周期 半天–1 天
- 可参数化、可批量，商业价值最高
- 典型：财经博主的数据视频、年终总结

**③ 排版/字效型**（HTML + CSS + GSAP）
- 文字动效、标题包装、转场
- 制作周期 1–3 小时
- 最容易起量，最适合日更
- 典型：金句视频、口播包装、课程片头

**④ 生成艺术型**（P5.js + Shader）
- 程序化图形、噪声、粒子系统
- 制作周期 2 小时–2 天
- 观赏性极强，适合做"网感"内容
- 典型：抽象视觉、音乐可视化、壁纸生成器

**给你的建议：先做 ③，用 ② 变现，用 ① 立人设，用 ④ 涨粉。**

理由：
- ③ 出片最快，能保证日更不断更（账号活着的底线）
- ② 能接商单（企业最愿意为"数据可视化"付钱）
- ① 是"哇塞时刻"，一条爆款顶十条普通视频（涨粉靠这个）
- ④ 是"算法友好型"，完播率高，适合做流量

## 1.2 为什么这个赛道现在能起号

三个结构性机会：

**机会一：AI 把"写代码"的门槛打没了**
两年前做代码动画，你得会 GLSL、懂矩阵、能调 Three.js 的渲染管线。现在你只需要会说人话——"给我一个紫青色流动的丝绸背景，带胶片颗粒"——AI 给你能跑的代码。**你的价值从"会写"变成"会判断"**：判断哪个效果高级、哪个节奏对、哪个方案能落地。

**机会二：观众的审美阈值被拉高了**
剪映模板那种"缩放+旋转+闪光"已经烂大街，观众一眼划走。代码动画出来的质感（真实的体积光、物理正确的粒子、噪声驱动的有机形变）是模板做不出来的。**稀缺性 = 流量。**

**机会三：这个赛道的内容供给极少**
你在抖音搜"Three.js"，出来的多是教程录屏，画质差、节奏拖。真正把"成品 + 过程 + 教学"三条线打通的人，一只手数得过来。**供给稀缺，需求在涨，这是最好的入场窗口。**

## 1.3 三条变现路径（按见效速度排）

**① 接单（最快见钱，1–3 个月起量）**

客户画像和报价（2026 年市场行情）：

| 类型 | 交付物 | 周期 | 报价区间 |
|---|---|---|---|
| 产品发布 15s | 3D/代码动画成片 | 5–7 天 | 8k–30k |
| 数据可视化视频 | 参数化模板 + 成片 | 3–5 天 | 5k–15k |
| 品牌片头 5s | 片头包装 | 2–3 天 | 2k–8k |
| 课程/知识付费包装 | 全套动效模板 | 5–10 天 | 10k–40k |
| 批量短视频代运营 | 100 条/月 | 持续 | 8k–20k/月 |

**关键：不要卖"视频"，卖"能批量出视频的系统"。** 你交付一个参数化模板 + 一份改参数的说明文档，客户自己就能出 100 条。客单价直接从 5k 拉到 5w，而且不用反复改稿。

**② 课程/知识付费（3–6 个月起量）**

你的这套东西天然适合做课：
- 引流课（9.9）：一条视频讲一个效果，送源码
- 系统课（399–999）：完整的"从 0 到成片"体系
- 高阶课（2000+）：参数化系统 + 商单接法

**注意：课程的核心不是"教技术"，是"给结果"。** 学员要的是"我也能做出一条这样的片子发抖音"，不是"我学会了 GLSL 语法"。

**③ SaaS / 工具（6–12 个月，最慢但天花板最高）**

把模板做成 Web 工具：用户输入文字/数据，点一下出视频。
- 定价：订阅制 99–299/月
- 目标客户：中小商家、自媒体团队、电商
- 技术栈：你这套 + Next.js + 云渲染（或本地渲染包）

---

# 第二部分 · 工具箱：7 个东西怎么分工

先把这张图刻在脑子里，后面所有代码都是它的展开。

```
┌─────────────────────────────────────────────────────────┐
│  第 4 层  资产层    Blender                               │
│           3D 模型、环境贴图、预渲染序列、几何节点          │
├─────────────────────────────────────────────────────────┤
│  第 3 层  空间层    Three.js                              │
│           3D 场景、相机、灯光、材质、后期                  │
├─────────────────────────────────────────────────────────┤
│  第 2 层  绘制层    Canvas 2D / P5.js / Shader(GLSL)      │
│           程序化图形、粒子、噪声、像素级效果               │
├─────────────────────────────────────────────────────────┤
│  第 1 层  时间层    GSAP（+ Remotion / HyperFrames 做封装）│
│           时间轴、缓动、编排、seek 定位                    │
├─────────────────────────────────────────────────────────┤
│  第 0 层  基础层    HTML / CSS / JS                       │
│           排版、布局、混合模式、字体                      │
└─────────────────────────────────────────────────────────┘

横切关注点：渲染器（把上面所有东西变成 MP4）
    ├── Remotion        （React 生态路线）
    └── HyperFrames     （纯 HTML 路线）
```

**核心认知：这 5 层不是"选一个用"，是"按需叠"。**

一条好的片子通常是这样叠的：
- Shader 做背景（占画面 60%，成本最低，效果最好）
- Canvas 做粒子/装饰（中层动感）
- HTML/CSS 做文字（信息传达，必须清晰）
- Three.js 做主体（如果有 3D 需求）
- Blender 提供模型/贴图（Three.js 的素材来源）
- GSAP 把所有层串在一条时间轴上
- 渲染器把它变成 MP4

## 2.1 HTML / CSS / JS —— 基础层

**它负责什么：** 一切"像素级排版"和"结构化视觉"。

这是你唯一**必须精通**的一层。原因：
- 文字是视频里信息密度最高的元素，文字排不好，片子永远廉价
- CSS 能做的东西远超想象：`mix-blend-mode`（混合模式）、`mask-image`（遮罩）、`backdrop-filter`（毛玻璃）、`clip-path`（裁切）、`filter`（滤镜）——这些组合起来能做 80% 的"高级感"
- 渲染器（Remotion / HyperFrames）最终都是渲染 HTML

**必须掌握的 6 个 CSS 武器：**

```css
/* 1. 混合模式：让图层"溶"在一起，而不是"贴"在一起 */
.layer { mix-blend-mode: screen; }     /* 亮部叠加，做光效/粒子必用 */
.layer { mix-blend-mode: overlay; }    /* 增强对比，做纹理 */
.layer { mix-blend-mode: color-dodge; }/* 强发光，慎用 */

/* 2. 遮罩：把网格/纹理压成"中心亮、边缘消失" */
.grid {
  mask-image: radial-gradient(circle at 50% 50%, #000 15%, transparent 72%);
}

/* 3. 文字渐变：一行 CSS 让标题有"质感" */
.title {
  background: linear-gradient(96deg, #8b3dff, #c879ff 40%, #19d9cb);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

/* 4. 模糊做景深：给背景层加模糊，主体立刻"跳"出来 */
.bg { filter: blur(24px) saturate(1.4); }

/* 5. 描边字：不用 SVG，一个 text-stroke 搞定 */
.outline {
  -webkit-text-stroke: 1.5px rgba(255,255,255,.6);
  color: transparent;
}

/* 6. 字体变量：给产品化的模板留配置口 */
:root {
  --font-display: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", "SF Mono", Consolas, monospace;
}
```

**踩坑清单（这些坑我都踩过）：**

- **字体加载不稳定** → 渲染时字体没准备好，字全是 fallback。必须 `await document.fonts.ready`，或者把字体文件内嵌成 base64。
- **`letter-spacing` 会触发重排** → 做字距动画时性能崩。改用 `transform: scaleX()` 或者在每个字外面包一层做位移。
- **`filter: blur()` 在超大元素上极慢** → 1920×1080 全屏模糊，一帧可能要 200ms。只在必要时用，且给元素加 `will-change: filter`。
- **中文换行不可控** → 用 `word-break: keep-all` + 手动 `<br>`，别指望自动排版好看。

## 2.2 GSAP —— 时间层（这是心脏）

**一句话：GSAP 决定"什么时候动什么"，是整个片子的指挥家。**

为什么不用 CSS animation / Web Animations API：
1. **GSAP 的 `timeline` 可以嵌套、可以 seek** —— 这是逐帧渲染的前提
2. **缓动曲线质量** —— GSAP 的 `expo.out`、`power4.out` 是工业级调过的，CSS 的 `cubic-bezier` 你得自己调半天
3. **`stagger`** —— 一个字一个字弹出来，一行代码
4. **可以驱动任意对象** —— 包括 WebGL 的 uniform、Canvas 的绘图参数，不只是 DOM

**必背的 8 个缓动：**

```
expo.out      → 极快起步，猛减速。标题入场、镜头推进的默认选择
power4.out    → 快起步，强减速。通用，比 expo 温柔
power2.inOut  → 对称缓入缓出。适合循环、呼吸感
back.out(1.7) → 冲过头再回来。活泼、有弹性，适合图标/卡片
elastic.out   → 弹簧。慎用，用多了廉价
sine.inOut    → 最自然。长位移、缓慢推拉
none          → 线性。只用于"进度条""匀速旋转"
steps(n)      → 跳变。做"数字跳动""故障感"
```

**"节奏"到底是什么？** —— 三句话：

1. **快慢要有反差。** 全片都是 0.5s 的动画 = 平。正确的做法是：0.15s 的快切 + 1.2s 的慢推，交替。
2. **重叠要精确。** 上一段还没结束，下一段已经开始 0.2s —— 这叫 `overlap`，是"流畅感"的来源。GSAP 里就是时间轴上的绝对时间错位。
3. **停顿是节奏的一部分。** 信息落地后必须停 0.5–1.5s，让观众消化。新手最爱犯的错是"全程不停"。

## 2.3 Canvas / P5.js —— 绘制层

**它负责什么：** 高性能的程序化图形。粒子、线条、几何、噪声、流体。

**Canvas 2D vs P5.js 怎么选：**

| | Canvas 2D | P5.js |
|---|---|---|
| 上手 | 中等（要懂 API） | 极简单（`ellipse()`、`rect()`） |
| 性能 | 高（直接调 API） | 中（多一层封装） |
| 灵活性 | 完全控制 | 有约定（`setup`/`draw`） |
| 适合 | 生产项目、性能敏感 | 快速原型、生成艺术、教学 |
| AI 生成代码 | 好 | 极好（P5 是 AI 最熟的绘图库之一） |

**建议：原型用 P5.js，生产用 Canvas 2D。**

**性能红线（1920×1080，60fps 下）：**

| 操作 | 安全上限 |
|---|---|
| `ctx.arc()` 画实心圆 | ~3000 个/帧 |
| `createRadialGradient()` | **~300 个/帧**（这是性能杀手，每个梯度对象都要新建） |
| `ctx.fillText()` | ~500 个/帧 |
| `drawImage()` | ~1000 次/帧 |
| `shadowBlur` | **尽量别用**，慢 10 倍 |

**我的粒子系统里那个光晕技巧，是性能关键：**

```js
// ✗ 慢：每个粒子建一个新 gradient（1100 个 = 1100 次对象分配）
const g = ctx.createRadialGradient(x, y, 0, x, y, size * 7);

// ✓ 快：预渲染一张光晕贴图，用 drawImage 贴
// （下面模块二会给完整实现）
```

## 2.4 Shader（GLSL）—— 材质层

**它负责什么：** 像素级的一切。噪声、扭曲、色带、体积光、水、烟、故障。

**为什么 Shader 是性价比最高的工具：**

一段 40 行的 GLSL，能做出 AE 里要挂 5 个特效层 + 调 20 个参数的效果，而且**在 GPU 上跑，几乎零成本**。你片子里的"背景高级感"，80% 来自 Shader。

**必须理解的三件事：**

**① 片元着色器就是一个函数：**
```glsl
// 输入：这个像素在哪（uv，0~1 范围）
// 输出：这个像素是什么颜色
void main() {
  gl_FragColor = vec4(uv.x, uv.y, 0.0, 1.0);  // 一个红绿渐变
}
```
就这么简单。它会对屏幕上**每一个像素**执行一次。1920×1080 = 207 万个像素 × 60 帧 = 每秒 1.2 亿次调用。GPU 干这个跟玩一样。

**② 噪声是"有机感"的来源：**

```glsl
// 伪随机（注意：必须是纯函数，不能读时钟）
float hash(vec2 p) {
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

// 值噪声：把随机"平滑"成连绵的山丘
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);   // 平滑插值
  return mix(mix(hash(i), hash(i + vec2(1,0)), u.x),
             mix(hash(i + vec2(0,1)), hash(i + vec2(1,1)), u.x), u.y);
}

// FBM：把噪声叠 5 层，每层频率×2、振幅÷2 → 云、烟、大理石
float fbm(vec2 p) {
  float v = 0.0, a = 0.5;
  for (int i = 0; i < 5; i++) { v += a * vnoise(p); p *= 2.02; a *= 0.5; }
  return v;
}
```

**记住：`fbm` 是万能钥匙。** 换个配色就是云，加个 `sin` 就是水，乘个方向向量就是风。

**③ 时间必须从外部注入：**

```glsl
uniform float u_time;   // ✗ 不要 gl_FragCoord 里算时间
                        // ✓ 由 JS 每帧传进来，值 = timeline 的当前秒数
```

这一条决定了你的片子能不能"确定性渲染"。细节在模块二展开。

## 2.5 Three.js —— 空间层

**什么时候该上 Three.js：**
- 需要真实的 3D 空间（相机运动、视差、景深）
- 需要真实材质（金属反射、玻璃折射、布料）
- 需要 3D 文字/模型

**什么时候不该上：**
- 只是想要个"立体感的文字" → CSS `perspective` + `transform: rotateX()` 就够了，别上 3D
- 只是想要粒子 → Canvas 便宜十倍
- 只是想要噪声背景 → Shader 直接画，不用建场景

**核心心智模型（Rate 三件套）：**

```
Scene（场景）  ← 所有物体的容器
  ├── Mesh（网格）    = Geometry（形状） + Material（材质）
  ├── Light（灯光）
  └── Camera（相机）  → 决定"从哪看"

Renderer（渲染器）  → 每帧把 Scene 从 Camera 的角度画出来
```

**做视频的关键差异（和做网页不同）：**

```js
// 网页版：靠 requestAnimationFrame 自己转
function animate() {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
}

// 视频版：外部驱动，seek 到哪画到哪
function renderAt(t) {
  camera.position.set(Math.sin(t * 0.3) * 5, 2, 8);   // 相机由 t 决定
  mesh.rotation.y = t * 0.5;
  renderer.render(scene, camera);                      // 画一次，不循环
}
```

**必须关掉的东西（否则渲染不稳定）：**

```js
renderer.setPixelRatio(1);                    // 固定 1，别跟随 devicePixelRatio
renderer.shadowMap.enabled = true;            // 但要固定 shadowMap 的更新
THREE.MathUtils.seededRandom(12345);          // 如果有随机，先播种
```

## 2.6 Blender —— 资产层

**它的定位：给代码动画提供"你手搓不出来的东西"。**

三个用法（按性价比排）：

**① 预渲染素材（最实用）**
在 Blender 里渲一段带 AI 通道的动画，导出 PNG 序列，拿到网页里当视频/序列帧贴图。
- 适合：复杂流体、布料解算、体积烟雾、精细 3D 渲染
- 优点：Blender 的 Cycles 渲染质量比 Three.js 实时渲染高一个数量级
- 缺点：不能实时改参数

**② 模型/贴图供给**
- 用 Blender 建模型 → 导 GLB → Three.js 加载
- 用 Blender 的着色器节点烘一张噪声贴图 → 网页里当纹理用

**③ 几何节点（Geometry Nodes）做程序化**
- 生成复杂结构（城市、森林、抽象雕塑）
- 导出成静态 GLB 或序列帧

**Blender 自动化脚本（不打开界面就能用）：**

```python
# blender -b scene.blend -P export.py
import bpy

# 1. 设置输出为 PNG 序列
scene = bpy.context.scene
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '//frames/f_'
scene.render.film_transparent = True          # 透明背景，方便合成

# 2. 设帧率和范围
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 120

# 3. 渲染
bpy.ops.render.render(animation=True)
```

```bash
# 一条命令跑完，不弹 GUI
blender -b my_scene.blend -P export.py
```

**给你的判断标准：** 如果这个效果 Three.js 能做 80 分，就别开 Blender。Blender 的学习成本是 Three.js 的 3 倍，而 90% 的镜头不需要它。

## 2.7 Remotion —— React 路线

**它是什么：** 用 React 组件写视频。`useCurrentFrame()` 给你当前帧号，你返回"这一帧长什么样"。

```jsx
// 一个最简单的 Remotion 组件
import { useCurrentFrame, interpolate } from "remotion";

export const Title = () => {
  const frame = useCurrentFrame();                    // 当前帧号，0,1,2...
  const opacity = interpolate(frame, [0, 30], [0, 1]); // 0→30帧 淡入
  return <h1 style={{ opacity, fontSize: 120 }}>Hello</h1>;
};
```

**优点：**
- 生态最成熟（2020 年就有了），文档、模板、社区全是现成的
- React 组件可复用的价值：一个 `<Title>` 组件，传 props 出 100 种标题
- 官方有云渲染服务（Remotion Lambda），可以并行渲 100 条
- 时间轴抽象干净：`Sequence`、`Series`、`interpolate`、`spring`

**缺点：**
- 必须会 React。如果你的技术栈是 Vue（你正是），这是额外成本
- LLM 写 Remotion 代码容易出错（它经常虚构不存在的 props、违反渲染规则）
- 构建慢，改一行要等 webpack/esbuild

**判断：** 如果你要长期做产品化（SaaS、批量渲染），Remotion 是正确选择。如果只是做内容，别上。

## 2.8 HyperFrames —— 纯 HTML 路线

**它是什么：** HeyGen 开源的 HTML-to-video 框架（Apache 2.0）。核心思路极简——**视频就是一个 HTML 文件，用 `data-*` 属性定义时间轴。**

```html
<div id="root"
     data-composition-id="main"
     data-start="0"
     data-duration="12"
     data-width="1920"
     data-height="1080">

  <!-- 每个元素自己声明：什么时候出现、持续多久、在哪条轨道 -->
  <h1 class="clip" data-start="0.8" data-duration="4.2" data-track-index="0">
    标题
  </h1>
</div>

<script>
  // 动画用 GSAP，和平时写网页一模一样
  const tl = gsap.timeline({ paused: true });
  tl.fromTo("h1", { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0);

  // 唯一的约定：注册给引擎
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
```

三条命令出片：

```bash
npx hyperframes init my-video    # 建项目
npx hyperframes preview          # 浏览器预览（可拖时间轴）
npx hyperframes render --output out.mp4   # 渲染
```

**它的确定性原理（这是重点，值得单独理解）：**

```
frame = floor(time × fps)      ← 帧号由时间算出，和机器快慢无关

对每一帧：
  1. 硬把 timeline seek 到 t = frame / fps
  2. 冻结所有时钟（performance.now、Date.now、rAF）
  3. 用 Chrome 的 beginFrame API 强制合成这一帧
  4. 截图 → 交给 FFmpeg
```

**这就是"确定性渲染"：同一份代码，跑 100 次，出来的 MP4 逐字节一致。** 慢机器只是渲得慢，一帧都不会丢。

**优点：**
- 零框架负担：就是 HTML + CSS + JS + GSAP，你已经会了
- **对 AI 极其友好**：LLM 写 HTML 几乎不出错，写 React 视频组件经常崩
- 免费、本地渲染、无水印
- 支持 4K、1–240fps、MP4/WebM/MOV(透明)/PNG 序列/GIF

**缺点：**
- 生态比 Remotion 小（2025 年才火）
- 复杂的时间轴嵌套不如 Remotion 的 `Sequence` 优雅
- 依赖 Node 22+ 和 FFmpeg

**判断：你是 Vue 技术栈，又想让 AI 帮你写代码 → HyperFrames 是最优解。**

## 2.9 选型决策表

照着这张表选，别纠结：

| 你的情况 | 选这个 |
|---|---|
| 第一次做，只想快点出片 | HTML + GSAP + HyperFrames |
| 要做 3D 大片 | Three.js（+ Blender 供素材）+ HyperFrames |
| 要做数据视频，要批量 | HTML + Canvas + Remotion（参数化极强） |
| 公司团队，要长期维护 | Remotion（工程化最好） |
| 要做生成艺术/实验视觉 | P5.js + Shader |
| 只想做单张图（封面、海报） | HTML + CSS + Playwright 截图 |
| 要接商单，客户要改 | HTML + GSAP + 参数化（JSON 配置）|

---

# 第三部分 · 三模块（生产流水线）

你把生产拆成「HTML美图 → 连拍 → 构建包」，这个拆法是对的，而且正好对应三种交付物：

```
模块一 HTML美图   →  单帧（封面、海报、分镜图）
       ↓ 同一个场景，加上时间轴
模块二 连拍       →  序列帧（视频）
       ↓ 加上参数化和打包
模块三 构建包     →  产品（模板、CLI、SaaS）
```

**关键认知：这不是三个独立的东西，是同一个东西的三次"降维/升维"。**

- 模块一是"时间轴长度 = 1 帧"的连拍
- 模块二是"时间轴长度 = N 帧"的美图
- 模块三是"参数化"的模块二

## 3.1 模块一 · HTML 美图

**目标：用代码生成"看起来像设计师做的"单张图。**

这是你所有内容的"视觉母版"。封面党、小红书图、视频分镜图，全从这里出。

### 3.1.1 美学的四个变量

任何一张"高级"的图，都在这四个维度上有明确的控制：

**① 色彩（最影响"贵不贵"）**

三条规则：
1. **最多 3 个主色 + 1 个强调色。** 超过就是"乱"。
2. **背景永远不是纯黑或纯白。** 纯黑 #000 是"廉价感"的头号来源。用 `#04050c`（带蓝的深色）、`#0a0a0f`（带紫的深色）。
3. **暗部要有色相。** 阴影里加一点蓝/紫，画面立刻"有空气"。

一个经过验证的配色（我这条片子用的）：

```css
:root {
  --ground:  #04050c;   /* 底色：深靛黑 */
  --ink:     #f2f4ff;   /* 主文字：带蓝的白，比纯白柔和 */
  --violet:  #8b3dff;   /* 主色：紫 */
  --cyan:    #19d9cb;   /* 强调：青 */
  --magenta: #c879ff;   /* 过渡：品红（紫和青之间的桥） */
}
```

为什么是紫+青？——**互补色相的高饱和组合，在深色背景上对比最强，且"科技感"最浓。** 这是所有 AI 产品视觉的默认解。

**② 构图（决定"看不看得懂"）**

- **三分法不如中心对称。** 短视频是竖屏小窗，中心构图最稳。
- **留白要够。** 标题周围至少留 15% 的空白，挤满 = 廉价。
- **视觉重量压在中心偏上。** 因为底部会被字幕、进度条、UI 遮挡。

**③ 层级（决定"先看什么"）**

一张图只允许有一个"视觉焦点"。做法：
- 焦点：最大、最亮、最饱和
- 次要：缩小到 1/3，降低饱和度
- 装饰：透明度 ≤ 30%

**④ 质感（决定"精不精致"）**

三个必做的质感处理，成本几乎为零：

```css
/* 1. 噪点：给纯色区域加"颗粒"，消除"数字感" */
.grain::after {
  content: "";
  position: absolute; inset: 0;
  background-image: url("data:image/svg+xml,..."); /* 一张噪点贴图 */
  opacity: 0.04;
  mix-blend-mode: overlay;
  pointer-events: none;
}

/* 2. 暗角：四角压暗，视线聚焦中心 */
.vignette::after {
  content: "";
  position: absolute; inset: 0;
  background: radial-gradient(circle at 50% 50%, transparent 40%, rgba(0,0,0,.55) 100%);
  pointer-events: none;
}

/* 3. 边缘光：给主体加一圈"逆光"，立刻立体 */
.rim {
  box-shadow: 0 0 60px rgba(139,61,255,.35), inset 0 0 40px rgba(25,217,203,.15);
}
```

### 3.1.2 完整代码：一个可复用的美图模板

```html
<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  :root {
    --ground: #04050c;
    --ink: #f2f4ff;
    --violet: #8b3dff;
    --cyan: #19d9cb;
  }
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body {
    width: 1080px; height: 1440px;      /* 小红书 3:4 */
    overflow: hidden;
    background: var(--ground);
    font-family: "Inter","PingFang SC","Microsoft YaHei",sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  #canvas-wrap {
    position: relative;
    width: 100%; height: 100%;
    isolation: isolate;
  }
  #bg {
    position: absolute; inset: 0;
    width: 100%; height: 100%;
    z-index: 0;
  }
  /* 暗角 */
  #canvas-wrap::after {
    content: "";
    position: absolute; inset: 0;
    background: radial-gradient(circle at 50% 45%,
                transparent 35%, rgba(0,0,0,.6) 100%);
    z-index: 2;
    pointer-events: none;
  }
  .content {
    position: absolute; inset: 0;
    z-index: 3;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 90px;
    gap: 40px;
  }
  .kicker {
    font-family: "JetBrains Mono", Consolas, monospace;
    font-size: 22px;
    letter-spacing: .4em;
    color: var(--cyan);
    text-transform: uppercase;
  }
  .headline {
    font-size: 132px;
    font-weight: 800;
    line-height: 1.02;
    letter-spacing: -.04em;
    color: var(--ink);
  }
  .headline em {
    font-style: normal;
    background: linear-gradient(100deg, var(--violet), #c879ff 45%, var(--cyan));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }
  .sub {
    font-size: 30px;
    line-height: 1.6;
    color: rgba(232,236,255,.55);
    letter-spacing: .06em;
  }
  .rule {
    width: 180px; height: 2px;
    background: linear-gradient(90deg, var(--cyan), transparent);
  }
</style>
</head>
<body>
<div id="canvas-wrap">
  <canvas id="bg"></canvas>
  <div class="content">
    <div class="kicker">AI CODE ANIMATION</div>
    <div class="headline">用代码<br>做<em>视觉</em></div>
    <div class="rule"></div>
    <div class="sub">不打开 AE，不拖时间轴。<br>一张图，四行命令。</div>
  </div>
</div>

<script>
  // 一个极简的 shader 背景：渐变 + 噪声 + 流动
  const canvas = document.getElementById('bg');
  const gl = canvas.getContext('webgl');
  canvas.width = 1080; canvas.height = 1440;

  const VERT = `
    attribute vec2 p;
    void main(){ gl_Position = vec4(p, 0.0, 1.0); }
  `;
  const FRAG = `
    precision highp float;
    uniform vec2 u_res;
    uniform float u_time;

    float hash(vec2 p){
      p = fract(p * vec2(123.34, 456.21));
      p += dot(p, p + 45.32);
      return fract(p.x * p.y);
    }
    float noise(vec2 p){
      vec2 i = floor(p), f = fract(p);
      vec2 u = f*f*(3.0-2.0*f);
      return mix(mix(hash(i), hash(i+vec2(1,0)), u.x),
                 mix(hash(i+vec2(0,1)), hash(i+vec2(1,1)), u.x), u.y);
    }
    float fbm(vec2 p){
      float v=0.0, a=0.5;
      for(int i=0;i<5;i++){ v+=a*noise(p); p*=2.02; a*=0.5; }
      return v;
    }
    void main(){
      vec2 uv = gl_FragCoord.xy / u_res;
      float aspect = u_res.x / u_res.y;
      vec2 p = (uv - 0.5) * vec2(aspect, 1.0) * 2.4;
      float t = u_time;

      float n = fbm(p + vec2(t*0.18, -t*0.12));
      n = fbm(p + n * 0.9);   // 域扭曲：让噪声"卷"起来

      vec3 base   = vec3(0.016, 0.020, 0.055);
      vec3 violet = vec3(0.42, 0.15, 0.72);
      vec3 cyan   = vec3(0.09, 0.78, 0.74);

      vec3 col = base;
      col = mix(col, violet, smoothstep(0.30, 0.72, n));
      col = mix(col, cyan,   smoothstep(0.62, 0.95, n) * 0.8);

      // 中心辉光
      float glow = 1.0 - smoothstep(0.0, 0.9, length((uv-0.5)*vec2(aspect,1.0)));
      col += violet * glow * 0.22;

      // 颗粒
      col += (hash(gl_FragCoord.xy + t) - 0.5) * 0.03;

      gl_FragColor = vec4(col, 1.0);
    }
  `;

  function sh(type, src){
    const s = gl.createShader(type);
    gl.shaderSource(s, src); gl.compileShader(s);
    if(!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  }
  const prog = gl.createProgram();
  gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT));
  gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG));
  gl.linkProgram(prog);
  gl.useProgram(prog);

  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'p');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

  const uRes = gl.getUniformLocation(prog, 'u_res');
  const uTime = gl.getUniformLocation(prog, 'u_time');
  gl.uniform2f(uRes, 1080, 1440);

  // 单帧渲染：给一个固定的 t，出图
  function renderAt(t){
    gl.uniform1f(uTime, t);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
  renderAt(2.4);   // ← 这里就是"美图"：挑一个好看的时刻，定格

  // 暴露给截图脚本
  window.__renderAt = renderAt;
</script>
</body>
</html>
```

### 3.1.3 四种导出路径

**路径 A：Playwright 截图（最推荐，无限分辨率）**

```python
# shot.py
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, args=["--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width":1080,"height":1440}, device_scale_factor=1)
    page = ctx.new_page()
    page.goto("http://127.0.0.1:8899/cover.html", wait_until="load")
    page.wait_for_timeout(800)                 # 等字体 + shader 就绪
    page.evaluate("() => window.__renderAt(2.4)")   # 指定时刻
    page.screenshot(path="cover_1080x1440.png")
    b.close()
```

想要 4K？改 `device_scale_factor=4`，出 4320×5760。**因为 dpr 一变，shader 也会自动按新分辨率算，画质是真的提升，不是插值放大。**

**路径 B：浏览器直接存（快速验证）**
`Ctrl+Shift+P` → "Capture full size screenshot"。适合调试，不适合生产。

**路径 C：SVG 导出（矢量，可无限放大）**
如果你的图是纯排版（没有 shader），可以把 DOM 序列化成 SVG。但 WebGL/Canvas 内容导不出来，所以只适合纯文字海报。

**路径 D：HTML 直出 PDF（做印刷品）**
```bash
# Chromium 的 PDF 引擎，能保留矢量文字
chrome --headless --print-to-pdf=poster.pdf --no-pdf-header-footer poster.html
```

### 3.1.4 模块一交付清单

做完一张图，检查这 6 项，全过才算"能发"：

- [ ] 缩到 200px 宽，还能看出在讲什么吗？（手机缩略图测试）
- [ ] 关掉声音、只看图，信息完整吗？
- [ ] 主色是否 ≤ 3 个？
- [ ] 最亮的元素是不是在你想让人看的地方？
- [ ] 文字边缘是否干净（没有模糊/锯齿）？
- [ ] 导出分辨率 ≥ 实际使用尺寸的 1.5 倍？

---

## 3.2 模块二 · 连拍

**目标：把"一帧"变成"一串帧"，再变成视频。**

这是整个体系的技术核心。做好了，你就有了一条"无限产能"的流水线。

### 3.2.1 为什么"确定性"是命门

先看一个真实会踩到的坑：

```js
// ✗ 灾难写法：用真实时钟
const start = performance.now();
function loop() {
  const t = (performance.now() - start) / 1000;
  draw(t);
  requestAnimationFrame(loop);
}
```

这条代码在浏览器里看着挺好。但渲染视频时会出三个致命问题：

**问题 1：丢帧。** 你的机器渲染某一帧时卡了 300ms（比如 GC 了一次），那 300ms 里该出的 18 帧就没了。视频会"一顿一顿"的。

**问题 2：不可重渲。** 客户说"第 3 秒那个粒子再多一点"，你改完重新渲染——结果整条片子的粒子位置全变了。因为 `performance.now()` 的起点每次都不一样。你永远没法做"局部修改"。

**问题 3：不能并行。** 想用 8 个进程同时渲染提速？每个进程的时钟起点都不同，拼起来就是乱的。

**正确写法：时间是参数，不是状态。**

```js
// ✓ 正确：t 从外面传进来
function draw(t) {
  const x = Math.sin(t * 2.0) * 100;    // 位置 = t 的纯函数
  const alpha = clamp((t - 1.0) / 0.5, 0, 1);
  // ...
}

// 外部驱动：想画哪一帧就画哪一帧
draw(3.25);
draw(7.80);
draw(0.00);   // 跳回去也完全一致
```

**判断标准：** 把整个 `draw(t)` 连同它的所有依赖，看成 `f(t) → 像素`。如果它是纯函数（同样的 t 必出同样的像素），你就有了一条确定性流水线。

**三个必须干掉的"时间污染源"：**

| 污染源 | 症状 | 解法 |
|---|---|---|
| `performance.now()` / `Date.now()` | 每次渲染都不一样 | 全部替换成传入的 `t` |
| `Math.random()` | 粒子位置每次随机 | 用固定 seed 的 PRNG（mulberry32） |
| `requestAnimationFrame` 循环 | 帧数和机器速度绑定 | 删掉循环，改由外部 for 循环驱动 |

**固定 seed 的 PRNG（必存这段）：**

```js
// mulberry32：32 位确定性伪随机，同一个 seed 永远出同一串数
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const rnd = mulberry32(20260220);   // 换这个数字 = 换一套随机布局
```

### 3.2.2 三种连拍架构

**架构 A：纯 CSS/DOM（最轻）**
- GSAP 驱动 DOM
- Playwright 逐帧截图
- 适合：字效、排版、UI 演示
- 上限：元素超过 500 个会卡

**架构 B：DOM + Canvas + Shader 混合（最实用）**
- 每个图层独立，互不干扰
- 适合：90% 的片子。

**架构 C：Three.js / WebGL 全场景（最重）**
- 一个 canvas 画完一切
- 适合：3D 大片
- 注意：必须关掉 `setPixelRatio` 自适应

### 3.2.3 逐帧捕获：完整实现

这是模块二的核心代码，已经在你的机器上跑通（12 秒 / 720 帧 / 约 24 秒渲完）。

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
render_frames.py — 确定性逐帧渲染器

原理和 HyperFrames / Remotion 完全一致：
    1. 起无头 Chrome，打开 composition
    2. 对第 f 帧算 t = f / fps
    3. 让页面把时间轴 seek 到 t
    4. 截图存 PNG
    5. ffmpeg 把 PNG 序列 + 音频合成 MP4
"""
import argparse, os, subprocess, time
from playwright.sync_api import sync_playwright


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--url", default="http://127.0.0.1:8899/")
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--duration", type=float, default=12.0)
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--height", type=int, default=1080)
    p.add_argument("--out", default="out/frames")
    p.add_argument("--video", default="out/main.mp4")
    p.add_argument("--audio", default="")
    p.add_argument("--skip-frames", action="store_true")
    p.add_argument("--crf", type=int, default=16)
    return p.parse_args()


def capture(a):
    os.makedirs(a.out, exist_ok=True)
    total = int(round(a.duration * a.fps))
    print(f"[render] {a.width}x{a.height} @ {a.fps}fps · 共 {total} 帧")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=[
            "--disable-blink-features=AutomationControlled",
            "--force-device-scale-factor=1",
            "--enable-unsafe-swiftshader",   # 无 GPU 也能跑 WebGL
            "--hide-scrollbars",
        ])
        ctx = browser.new_context(
            viewport={"width": a.width, "height": a.height},
            device_scale_factor=1,
        )
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        page.goto(a.url, wait_until="networkidle", timeout=60000)
        # 等 composition 注册完成
        page.wait_for_function("window.__renderAt !== undefined", timeout=30000)

        t0 = time.time()
        for f in range(total):
            t = f / a.fps
            page.evaluate("(t) => window.__renderAt(t)", t)
            # 关键：等两帧 rAF，确保 DOM/CSS 变更已合成
            page.evaluate("() => new Promise(r => requestAnimationFrame("
                          "() => requestAnimationFrame(r)))")
            page.screenshot(path=os.path.join(a.out, f"f_{f:05d}.png"), type="png")

            if f % max(1, a.fps * 2) == 0 or f == total - 1:
                el = time.time() - t0
                done = f + 1
                print(f"  frame {done:4d}/{total}  {el:6.1f}s  "
                      f"ETA {el/done*(total-done):5.1f}s", flush=True)

        if errors:
            print("[!] 页面报错:")
            for e in errors[:10]:
                print("   ", e)
        browser.close()


def encode(a):
    os.makedirs(os.path.dirname(os.path.abspath(a.video)) or ".", exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-stats",
           "-framerate", str(a.fps), "-i", os.path.join(a.out, "f_%05d.png")]
    if a.audio and os.path.exists(a.audio):
        cmd += ["-i", a.audio]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    if a.audio and os.path.exists(a.audio):
        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += [a.video]
    subprocess.run(cmd, check=True)
    print(f"[encode] → {a.video}")


if __name__ == "__main__":
    a = parse_args()
    if not a.skip_frames:
        capture(a)
    encode(a)
```

**跑起来：**

```bash
# 1. 起静态服务（另开一个终端）

# 2. 渲染
python engine/render_frames.py \
    --url http://127.0.0.1:8899/ \
    --fps 60 --duration 12 \
    --out out/frames \
    --video ../out/ai_code_animation_16x9_60fps.mp4 \
    --crf 16
```

**三个关键细节（不写会出 bug，我全踩过）：**

**① 必须等两帧 rAF。**
`evaluate` 完就截图，会截到"上一帧"。为什么？因为 DOM 属性改了，但浏览器还没走完"样式计算 → 布局 → 绘制 → 合成"的流水线。等两次 `requestAnimationFrame` 才能保证合成完成。

**② `device_scale_factor=1` 不能省。**
不设的话，高分屏上会按 2x 截，图变成 3840×2160，ffmpeg 按 1920 编码会糊。

**③ 页面里不能有 rAF 循环。**
如果你的 scene.js 里还有 `requestAnimationFrame(tick)`，它会在截图时继续跑，导致"截图时刻"和"timeline 时刻"不一致。**必须删掉所有自动播放循环。**

### 3.2.4 缓动与节奏：可量化的方法论

新手做动效最大的问题：**凭感觉调，调不出来。**

给你一套可以照抄的参数：

**入场动画（0.5–0.8s）**
```js
gsap.fromTo(el,
  { opacity: 0, y: 24, filter: "blur(10px)" },   // 从"虚焦+偏下"开始
  { opacity: 1, y: 0,  filter: "blur(0px)",
    duration: 0.72, ease: "expo.out" }            // expo.out：猛起步，柔落地
);
```

**逐字入场（stagger）**
```js
gsap.fromTo(chars,
  { opacity: 0, yPercent: 34, rotateX: -72, filter: "blur(12px)" },
  { opacity: 1, yPercent: 0,  rotateX: 0,   filter: "blur(0px)",
    duration: 0.78, ease: "expo.out",
    stagger: { each: 0.052, from: "start" } }    // 每字间隔 52ms
);
```
> `each: 0.052` 这个数是调出来的：太快（<0.03）像故障，太慢（>0.09）拖沓。**0.05 是"高级感"的甜点。**

**呼吸感（长镜头必备）**
```js
// 12 秒的片子，不能一直静止，否则观众以为卡住了
gsap.to(stage, {
  y: -16, scale: 1.012,
  duration: 8.2, ease: "sine.inOut"
}, 3.3);
```
> 位移量要**小到"几乎察觉不到"**（16px / 1080 = 1.5%），但持续 8 秒。这就是"镜头在呼吸"的秘密。

**节奏模板（12 秒片的黄金结构）**

| 时间段 | 内容 | 时长 |
|---|---|---|
| 0.0–1.0s | 背景浮现、气氛铺底 | 1.0s |
| 0.5–1.5s | 眉标/小字入场 | 0.8s |
| 0.8–2.5s | 主标题逐字入场 | 1.7s |
| 2.4–3.2s | 分隔线 + 副标题 | 0.8s |
| 3.0–3.6s | HUD/装饰就位 | 0.6s |
| 3.6–10.5s | 主体停留 + 缓慢呼吸 | 6.9s |
| 10.5–12.0s | 压暗收尾 | 1.5s |

**这个结构可以直接套 90% 的短视频文案。**

### 3.2.5 音频同步的三种做法

**做法 A：视频先做，音频后配（最简单）**
渲染出无声 MP4 → 丢进剪映 → 加音乐/配音 → 对齐。适合日更。

**做法 B：音频先定，动画卡点（最专业）**
1. 先定 BGM，量出 BPM
2. 算每拍的秒数：`beat = 60 / bpm`
3. 动画关键帧全部对齐到 `n * beat`

```js
const BPM = 120;
const beat = 60 / BPM;      // 0.5s

// 每个字落在半拍上
gsap.fromTo(chars, {...}, {
  ...,
  stagger: { each: beat / 2 }   // 0.25s
});
```

**做法 C：渲染时直接混音（最工程化）**
```bash
python engine/render_frames.py ... --audio bgm.wav
# 脚本里已经处理：ffmpeg 会把 bgm.wav 混进 MP4
```

### 3.2.6 模块二交付清单

- [ ] `render_frames.py` 跑通，能出 MP4
- [ ] 退到 0s、跳到 6s、跳到 11s，画面都正确（不是空白/错位）
- [ ] 同一份代码连渲两次，两个 MP4 的 md5 一致（真确定性）
- [ ] 删掉所有 `requestAnimationFrame` 循环
- [ ] 所有 `Math.random()` 换成 seeded PRNG
- [ ] 成片抽 3 帧看，没有丢帧/跳帧

**验证确定性的命令：**
```bash
# 渲两次，比 md5
python engine/render_frames.py ... --video a.mp4
python engine/render_frames.py ... --video b.mp4
md5sum a.mp4 b.mp4      # 两个哈希必须一致
```

---

## 3.3 模块三 · 构建包

**目标：把"一条片子"变成"一个能批量出货的产品"。**

这是你从"接单打工"跳到"卖系统"的关键一步。也是你 SaaS 的雏形。

### 3.3.1 什么叫"构建包"

一个构建包 = **可执行文件 + 配置 + 素材 + 文档**，客户拿到后：

```
双击 → 改 config.json → 出片
```

具体包含四样东西：

```
my-template/
├── index.html              # composition（模板本体）
├── src/                    # 图层代码
├── config.json             # 参数（客户只改这个）
├── assets/
│   ├── vendor/gsap.min.js  # 依赖本地化，别用 CDN
│   ├── fonts/              # 字体内嵌
│   └── audio/              # BGM
├── render.py               # 渲染脚本（打包成 exe 或直接给 py）
└── README.md               # 一页纸说明书
```

### 3.3.2 参数化：一个模板出 100 条片

核心思路：**模板里不写死任何内容，全部从 `config.json` 读。**

```json
{
  "title": "用代码做视觉",
  "titleAccent": "视觉",
  "subtitle": "不打开 AE，不拖时间轴。一张图，四行命令。",
  "kicker": "AI CODE ANIMATION",
  "duration": 12,
  "fps": 60,
  "palette": {
    "ground": "#04050c",
    "violet": "#8b3dff",
    "cyan": "#19d9cb"
  },
  "output": "out/video.mp4"
}
```

`index.html` 里这样消费：

```js
const CONFIG_URL = new URLSearchParams(location.search).get("config") || "config.json";

fetch(CONFIG_URL).then(r => r.json()).then(cfg => {
  // 1. 注入文案
  document.querySelector(".kicker").textContent = cfg.kicker;

  // 2. 注入配色（改 CSS 变量，整个主题跟着变）
  const root = document.documentElement;
  root.style.setProperty("--ground", cfg.palette.ground);
  root.style.setProperty("--violet", cfg.palette.violet);
  root.style.setProperty("--cyan", cfg.palette.cyan);

  // 3. 按文案长度自动算字号（这行是"能不能商用"的分水岭）
  const chars = cfg.title.length;
  const size = chars <= 6 ? 172 : chars <= 10 ? 140 : 108;
  document.querySelector(".headline").style.fontSize = size + "px";

  // 4. 构建时间轴
  buildTimeline(cfg);
});
```

> **第 3 步的"自动字号"是重点。** 客户永远会给你超长的标题，模板必须能自己伸缩，否则每条都要人工调——那就不叫模板了。

**批量出片的脚本（20 行）：**

```python
import json, subprocess, os, sys

def render_one(cfg_path, out_path):
    subprocess.run([
        sys.executable, "engine/render_frames.py",
        "--url", f"http://127.0.0.1:8899/?config={cfg_path}",
        "--fps", "60", "--duration", "12",
        "--out", f"tmp/{os.path.basename(cfg_path)}_frames",
        "--video", out_path,
    ], check=True)

# 从一张 Excel/CSV 读 100 条文案，逐个渲
import csv
with open("batch.csv", encoding="utf-8") as f:
    for i, row in enumerate(csv.DictReader(f)):
        cfg = {"title": row["title"], "subtitle": row["sub"], "duration": 12, "fps": 60}
        cfg_path = f"tmp/cfg_{i}.json"
        os.makedirs("tmp", exist_ok=True)
        json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False)
        render_one(cfg_path, f"out/batch_{i:03d}.mp4")
        print(f"[{i}] done")
```

**这就是你卖 5 万块的东西。** 客户给你 100 条文案，你早上跑一遍脚本，下午交付 100 条成片。

### 3.3.3 打包分发：三种形态

**形态 A：源码包（接单交付用）**
zip 压缩，附 README。客户有技术人员就能改。

**形态 B：可执行程序（卖给不懂技术的客户）**
```bash
# 用 PyInstaller 把 render.py 打包成 exe
pyinstaller --onefile --add-data "index.html;." --add-data "src;src" render.py
# 产出 dist/render.exe，客户双击就能跑
```

**形态 C：Web 服务（SaaS 形态）**
```
前端：一个表单（输入标题、选配色）
后端：FastAPI 接收 → 调渲染 → 返回视频 URL
```

```python
# 最小可用的 SaaS 后端
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import uuid, subprocess, os

app = FastAPI()
JOBS = {}

class Brief(BaseModel):
    title: str
    subtitle: str = ""
    palette: str = "violet"

@app.post("/render")
def render(brief: Brief, bg: BackgroundTasks):
    job_id = uuid.uuid4().hex[:8]
    JOBS[job_id] = {"status": "queued"}
    bg.add_task(_do_render, job_id, brief)
    return {"job_id": job_id}

def _do_render(job_id, brief):
    JOBS[job_id]["status"] = "rendering"
    # 写 config → 调 render_frames.py → 上传 OSS
    ...
    JOBS[job_id]["status"] = "done"
    JOBS[job_id]["url"] = f"/videos/{job_id}.mp4"

@app.get("/jobs/{job_id}")
def status(job_id: str):
    return JOBS.get(job_id, {"status": "not_found"})
```

### 3.3.4 模块三交付清单

- [ ] 客户只改 `config.json` 就能出完全不同的片子
- [ ] 超长标题不会溢出（自动字号生效）
- [ ] 换配色不影响布局（CSS 变量生效）
- [ ] 依赖全部本地化（断网也能渲）
- [ ] 有一条命令批量出 10 条片的能力
- [ ] README 一页纸，非技术人员能看懂

---
# 第四部分 · 三阶段工作流

你把工作流拆成「画风形象 → 动作节奏 → 联调」，这个划分抓住了核心矛盾：

**画风 = 静态好看（美术问题）**
**节奏 = 动态舒服（时间问题）**
**联调 = 整体成立（工程问题）**

三个问题的解法完全不同，混在一起做就会互相拖死。**必须串行。**

## 4.1 阶段一：画风与形象

**目标：先做出"一帧截下来就能当封面"的画面，完全不管动。**

### 为什么必须先做静态

新手最常见的错误：一边调动画一边调画面。结果改一个参数，整个片子要重渲一遍，10 秒的片子调一天。

正确顺序：**把画面定死 → 再往上加时间轴。** 静态定稿后，加动画只是"给已有的图层写 from/to"，效率提升 5 倍以上。

### 画风的三个锚点

**锚点 1：参考图（Reference）**

不要凭空想。先找 3–5 张你想要的视觉，提取三个东西：

| 提取项 | 怎么提 | 用在哪 |
|---|---|---|
| 色板 | 吸管吸 5 个主色，按明度排序 | CSS 变量 |
| 明度结构 | 暗部占比多少？亮部多亮？ | shader 的 base 色 |
| 质感 | 是颗粒感？还是玻璃感？有噪点吗？ | 后期处理 |

```bash
# 一条命令提取任意图片的主色板（需要 ImageMagick）
magick convert ref.jpg -colors 6 -unique-colors -depth 8 palette.png
```

**锚点 2：风格函数（Style as Code）**

把你的"画风"写成可复用的代码。这是你区别于 AE 用户的核心资产：

```js
// style.js — 你的"视觉签名"，所有片子都从这里取
export const STYLE = {
  // 1. 色彩
  palette: {
    ground:  "#04050c",
    ink:     "#f2f4ff",
    primary: "#8b3dff",
    accent:  "#19d9cb",
    mid:     "#c879ff",
  },
  // 2. 字体
  type: {
    display: ["Inter", "PingFang SC", "Microsoft YaHei"],
    mono:    ["JetBrains Mono", "Consolas"],
    headlineSize: 172,
    trackingTight: "-0.05em",
    trackingWide: "0.4em",
  },
  // 3. 质感参数（直接喂给 shader）
  material: {
    grainAmount: 0.03,      // 颗粒强度
    vignetteStart: 0.4,     // 暗角起点
    glowStrength: 0.22,     // 辉光
    noiseScale: 2.4,        // 噪声频率
    fbmOctaves: 5,          // 噪声层数
  },
  // 4. 运动语言
  motion: {
    easeIn: "expo.out",     // 入场
    easeOut: "power2.in",   // 出场
    easeBreath: "sine.inOut",
    staggerChar: 0.052,     // 逐字间隔
    enterDuration: 0.78,
  },
};
```

**有了这个文件，你的"风格"就变成了常量。** 换项目只改这个文件，所有片子的视觉立刻统一——这就是"个人视觉识别度"的工程化实现。

**锚点 3：形象（如果要用角色/主体）**

要"形象"的话，三条路：

1. **纯几何抽象**（推荐，成本最低）— 圆、线、网格、粒子云。不涉及"画得像不像"的问题。
2. **AI 生成**（Midjourney / SD）→ 拿到图 → 抠图 → 当贴图用。⚠️ 注意：AI 图放视频里会"看起来是照片"，和代码生成的图形质感不统一，要加噪点/色调映射统一质感。
3. **Blender 建模**（最贵）— 适合长期 IP。

> **给你的建议：前 20 条片子全部用"纯几何 + 文字"，不要碰角色。** 抽象视觉没有"画崩"的风险，而且更符合"科技感"调性。

### 阶段一的验收标准

```
把画面截一张图，发给 3 个朋友，问："这看起来专业吗？"
3 个人都说"像大厂做的" → 过。
有人说"像 PPT" → 回去改色彩和质感。
```

### 阶段一的效率技巧

**做一个"画风调试台"（10 分钟搭好，省你 100 小时）：**

```html
<!-- debug.html — 用滑块实时调参数，调好了直接复制 CSS -->
<div id="panel" style="position:fixed;right:0;top:0;width:280px;background:#111;padding:16px;z-index:999;font:12px monospace;color:#0f0">
  <label>主色 <input type="color" id="primary" value="#8b3dff"></label><br>
  <label>强调 <input type="color" id="accent" value="#19d9cb"></label><br>
  <label>噪点 <input type="range" id="grain" min="0" max="0.15" step="0.005" value="0.03"></label><br>
  <label>辉光 <input type="range" id="glow" min="0" max="1" step="0.01" value="0.22"></label><br>
  <label>模糊 <input type="range" id="blur" min="0" max="40" step="1" value="0"></label><br>
  <pre id="out"></pre>
</div>
<script>
  const $ = id => document.getElementById(id);
  function apply() {
    const root = document.documentElement;
    root.style.setProperty("--violet", $("primary").value);
    root.style.setProperty("--cyan", $("accent").value);
    if (window.GLLayer) {
      window.GLLayer.setParams({
        grain: +$("grain").value,
        glow: +$("glow").value,
      });
    }
    $("out").textContent = JSON.stringify({
      primary: $("primary").value,
      accent: $("accent").value,
      grain: +$("grain").value,
      glow: +$("glow").value,
    }, null, 2);
  }
  ["primary","accent","grain","glow","blur"].forEach(id => $(id).addEventListener("input", apply));
</script>
```

**用法：** 打开 `http://127.0.0.1:8899/?debug=1`，拖滑块，满意了把 `<pre>` 里的 JSON 复制进 `style.js`。

## 4.2 阶段二：动作与节奏

**目标：让静态画面"活"起来，而且活得有节奏。**

### 节奏的四层结构

一条片子的动效，必须分成四个层次，否则会"全都在动 = 看起来乱"：

| 层 | 速度 | 例子 | 作用 |
|---|---|---|---|
| **底噪层** | 极慢（5–10s 周期） | 背景噪声流动、粒子缓慢漂移 | 让画面"活着"，但不抢注意力 |
| **主体层** | 中速（0.7–1.5s） | 标题入场、卡片位移 | 传递核心信息 |
| **强调层** | 快（0.15–0.4s） | 高光扫过、数字跳动、闪白 | 制造"节拍感" |
| **装饰层** | 极快（0.05–0.2s） | 粒子迸发、线条抽动 | 增加细节密度 |

**新手错误：所有东西都用"主体层"的速度。** 结果就是"什么都动，但什么都不突出"。

**正确做法：底噪层常驻，主体层按信息出现，强调层每个信息点来一次，装饰层撒一点。**

### 动作设计的四个原则

**原则 1：位移要有"物理感"**

```js
// ✗ 机械
gsap.to(el, { x: 100, duration: 1, ease: "none" });

// ✓ 有惯性（快起步、慢落地）
gsap.to(el, { x: 100, duration: 0.8, ease: "expo.out" });
```

**原则 2：入场必须有"预备动作"**

真实世界里没有东西是"突然出现"的。加一点反向位移、模糊、缩放，会立刻"高级"：

```js
// 从下往上弹入（经典）
{ y: 40, opacity: 0, filter: "blur(10px)" }  →  { y: 0, opacity: 1, filter: "blur(0px)" }

// 从"过曝"恢复正常（更高级）
{ opacity: 0, filter: "brightness(3) blur(20px)", scale: 1.15 }
  →  { opacity: 1, filter: "brightness(1) blur(0px)", scale: 1 }
```

**原则 3：错位（stagger）比同时更高级**

```js
// 平庸：所有字一起出现
gsap.fromTo(chars, {opacity:0}, {opacity:1, duration:.5});

// 高级：逐字错开 52ms
gsap.fromTo(chars, {opacity:0}, {
  opacity: 1, duration: 0.6, stagger: { each: 0.052 }
});
```

**原则 4：留白（hold）是节奏的一半**

```js
// 时间轴上的"空档"要写明白，别让东西一直动
tl.addLabel("holdStart", 3.4);
tl.to({}, { duration: 6.5 }, "holdStart");   // 空一段，只让底噪层动
```

### 动作库（直接抄）

```js
// ── 1. 标题逐字翻入（最常用）──
gsap.fromTo(chars,
  { opacity: 0, yPercent: 34, rotateX: -72, filter: "blur(12px)", scale: 0.92 },
  { opacity: 1, yPercent: 0, rotateX: 0, filter: "blur(0px)", scale: 1,
    duration: 0.78, ease: "expo.out",
    stagger: { each: 0.052, from: "start" } },
  0.78
);

// ── 2. 线条从中间展开 ──
gsap.fromTo(rule,
  { width: 0, opacity: 0 },
  { width: 460, opacity: 0.95, duration: 0.75, ease: "expo.out" },
  2.42
);

// ── 3. 四角 HUD 依次就位 ──
gsap.fromTo(huds,
  { opacity: 0, y: 10 },
  { opacity: 1, y: 0, duration: 0.5, ease: "power2.out", stagger: 0.13 },
  2.92
);

// ── 4. 进度条匀速推进（唯一该用 linear 的地方）──
gsap.fromTo(bar, { width: "0%" }, { width: "100%", duration: 8.6, ease: "none" }, 3.1);

// ── 5. 长镜头呼吸（让画面不死）──
gsap.to(stage, { y: -16, scale: 1.012, duration: 8.2, ease: "sine.inOut" }, 3.3);

// ── 6. 收尾压暗而不是淡出（更高级）──
tl.to(bg, { k: 0.25, duration: 1.5, ease: "power2.in" }, 10.6);
tl.to(veil, { opacity: 1, duration: 1.15, ease: "power2.in" }, 10.85);

// ── 7. 数字跳动（信息型视频必备）──
const counter = { v: 0 };
gsap.to(counter, {
  v: 12847, duration: 1.6, ease: "power3.out",
  onUpdate: () => numEl.textContent = Math.round(counter.v).toLocaleString(),
});

// ── 8. 故障闪（强调用）──
gsap.to(el, {
  keyframes: [
    { x: -8, filter: "hue-rotate(90deg)", duration: 0.05 },
    { x: 6,  filter: "hue-rotate(-60deg)", duration: 0.05 },
    { x: 0,  filter: "hue-rotate(0deg)", duration: 0.06 },
  ],
  ease: "steps(1)",
});
```

### 阶段二的验收标准

```
1. 0.25 倍速看：每个动作的"起步"和"落地"都清楚吗？
2. 2 倍速看：还能看懂在讲什么吗？（快节奏视频必测）
3. 关掉画面只听 BGM，动效的"节拍"和音乐对得上吗？
4. 截取任意 2 秒连续播放，有没有"卡顿感"？
```

## 4.3 阶段三：联调

**目标：把所有层拼起来，确认它们在同一根时间轴上不会互相打架。**

### 联调要解决的五个冲突

**冲突 1：图层遮挡**

多个 `position:absolute; inset:0` 的层叠在一起，谁的 `z-index` 对？

```css
/* 建立明确的图层栈，别用 999 */
#gl      { z-index: 0; }   /* 背景 */
#fx      { z-index: 1; }   /* 粒子 */
.overlay { z-index: 2; }   /* 网格/纹理 */
.stage   { z-index: 3; }   /* 文字 */
.hud     { z-index: 4; }   /* 角标 */
.veil    { z-index: 5; }   /* 黑场 */
```

**冲突 2：混合模式相互污染**

`mix-blend-mode` 会影响整层。如果粒子层用了 `screen`，而它的父层也用了 `screen`，会出意外。

```css
/* 解法：把根容器隔离，让混合模式只在容器内生效 */
#root { isolation: isolate; }
```

**这一行是必须加的。** 不加的话，`mix-blend-mode` 会和外部的浏览器背景混合，渲染出来颜色全错。

**冲突 3：时间轴打架**

两个 tween 同时改同一个属性，GSAP 会按"最后创建者胜"处理，结果不可预测。

```js
// ✗ 危险：两个 tween 都动 stage 的 y
tl.to(stage, { y: -16, duration: 8 }, 3.3);
tl.to(stage, { y: 0, duration: 1 }, 9);    // 会覆盖上面那个的中段

// ✓ 安全：用 overwrite 明确声明，或分开动不同属性
tl.to(stage, { y: -16, duration: 8, overwrite: "auto" }, 3.3);
```

**冲突 4：字体不一致**

预览时字体好看，渲染时变成默认字体。

```js
// 必须在渲染前等字体就绪
await document.fonts.ready;

// 或者在 scene.js 里：
if (document.fonts && document.fonts.ready) {
  document.fonts.ready.then(() => { tl.seek(tl.time()); });
}
```

**更彻底的做法：字体转 base64 内嵌。**

```css
@font-face {
  font-family: "MyDisplay";
  src: url("data:font/woff2;base64,d09GMgABAAAAA...") format("woff2");
}
```

```bash
# 把字体文件转成 base64
base64 -w 0 font.woff2 > font.b64
```

**冲突 5：`performance` 抖动**

文字在动画过程中"跳字"（换行位置变了）。

```css
/* 解法：锁死容器宽度 + 禁止自动换行 */
.headline { white-space: nowrap; }
.line     { white-space: nowrap; }
```

### 联调的检查流程（照着跑一遍）

```
□ 1. 0s 截图 → 是黑场还是第一帧画面？（应该是"接近黑"的过渡帧）
□ 2. 3s 截图 → 标题完全落定了吗？
□ 3. 6s 截图 → 所有元素都在正确位置吗？
□ 4. 11.8s 截图 → 是否已经开始淡出？
□ 5. 连渲两次，md5 一致吗？
□ 6. 用 ffprobe 检查帧数是否正确
□ 7. 在另一台机器/另一个分辨率下打开，版式还成立吗？
```

**第 6 步的命令：**

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=nb_frames,r_frame_rate,duration \
  -of default=nw=1 out/main.mp4

# 期望：
# nb_frames=720          ← 12s × 60fps
# r_frame_rate=60/1
# duration=12.000000
```

### 多端适配（自媒体必备）

同一条内容要发抖音（9:16）、B 站（16:9）、小红书（3:4）。**不要做三个版本，做一个参数化版本。**

```js
// layout.js — 三种画幅，一套代码
const LAYOUTS = {
  "16x9":  { w: 1920, h: 1080, headline: 172, padding: 90,  hud: true  },
  "9x16":  { w: 1080, h: 1920, headline: 108, padding: 72,  hud: false },  // 竖屏留白少
  "3x4":   { w: 1080, h: 1440, headline: 118, padding: 80,  hud: false },
};

const layout = LAYOUTS[new URLSearchParams(location.search).get("ratio") || "16x9"];
document.documentElement.style.setProperty("--stage-w", layout.w + "px");
document.documentElement.style.setProperty("--stage-h", layout.h + "px");
document.documentElement.style.setProperty("--headline", layout.headline + "px");
```

竖屏的版式要点（和横屏差异很大）：
- **字号相对更大**：手机上看，1080 宽配 108px 标题 ≈ 横屏 1920 配 192px
- **边距更小**：竖屏信息密度要更高
- **上下各留 15% 安全区**：抖音底部有文案、顶部有状态栏
- **HUD 去掉**：小屏看不清，纯噪音

---
# 第五部分 · 三个完整实战项目

每个项目都能在 2–4 小时内做完，并且**直接可以当一期视频发**。

## 项目 1：15 秒科技感片头（难度 ★☆☆）

**产出：** 一条 15s / 1080×1920 竖屏片头，可复用到所有视频开头。

**为什么先做这个：** 片头是你所有内容的第一印象。做一次，用一年。

### 结构设计

| 时间 | 内容 | 技术点 |
|---|---|---|
| 0–1.5s | 黑色背景，一道光扫过 | CSS 渐变 + transform |
| 1.5–3s | 标题逐字炸入 | GSAP stagger + blur |
| 3–6s | 副标题 + 网格浮现 | mask-image |
| 6–10s | Shader 背景流动，标题呼吸 | WebGL fbm |
| 10–13s | 标签逐个弹出 | back.out 缓动 |
| 13–15s | 整体收束 + 亮度脉冲 | scale + brightness |

### 核心代码（时间轴部分）

```js
const tl = gsap.timeline({ paused: true });

// 1. 光扫过
tl.fromTo(".sweep",
  { xPercent: -120, opacity: 1 },
  { xPercent: 120, duration: 0.9, ease: "power2.inOut" }, 0.2);

// 2. 标题炸入（注意每个字的随机偏移要 seeded）
const chars = gsap.utils.toArray(".ch");
tl.fromTo(chars,
  { opacity: 0, scale: 2.4, filter: "blur(24px)", y: () => rnd() * 60 - 30 },
  { opacity: 1, scale: 1, filter: "blur(0px)", y: 0,
    duration: 0.5, ease: "expo.out",
    stagger: { each: 0.04, from: "random" } }, 1.5);

// 3. 副标题
tl.fromTo(".sub",
  { opacity: 0, letterSpacing: "0.8em" },
  { opacity: 1, letterSpacing: "0.22em", duration: 1.2, ease: "power2.out" }, 3.0);

// 4. 标签逐个弹出（back.out 有弹性）
tl.fromTo(".tag",
  { opacity: 0, y: 30, scale: 0.7 },
  { opacity: 1, y: 0, scale: 1,
    duration: 0.55, ease: "back.out(1.9)", stagger: 0.12 }, 10.2);

// 5. 收尾脉冲
tl.to("#root", { scale: 1.04, filter: "brightness(1.6)", duration: 0.18,
                 yoyo: true, repeat: 1, ease: "power2.in" }, 13.2);
```

### 这条片子的"商用价值"

做完之后，你可以：
- 卖片头模板（500–2000/个）
- 当所有视频的固定开场（建立品牌识别）
- 作为"作品集"第一条

---

## 项目 2：数据排行榜动画（难度 ★★☆）

**产出：** 一条 30s 的 Top10 排行榜，自动根据 JSON 数据生成。

**为什么做这个：** 这是**最容易接商单**的品类。企业年度总结、行业报告、财报解读、比赛结果——全需要这个。

### 数据结构

```json
{
  "title": "2026 年 AI 编程工具使用率",
  "unit": "%",
  "items": [
    { "name": "Cursor",       "value": 42.3, "color": "#8b3dff" },
    { "name": "GitHub Copilot","value": 31.7, "color": "#19d9cb" },
    { "name": "Claude Code",  "value": 18.4, "color": "#c879ff" },
    { "name": "Windsurf",     "value": 12.9, "color": "#ff6b9d" },
    { "name": "Codeium",      "value":  8.2, "color": "#ffb347" }
  ]
}
```

### 核心：条形图的"生长"动画

```js
/**
 * 排行榜动画的核心：每一条的宽度 = f(t)
 * 关键是算出"这一条应该在什么时刻开始长、长多久"
 */
function buildRankingBars(data) {
  const MAX = Math.max(...data.items.map(d => d.value));
  const START = 1.0;          // 1 秒后开始
  const PER_ITEM = 1.6;       // 每条 1.6 秒
  const DELAY = 0.35;         // 每条错开 0.35 秒

  const tl = gsap.timeline({ paused: true });

  data.items.forEach((item, i) => {
    const row = document.querySelector(`[data-row="${i}"]`);
    const bar = row.querySelector(".bar");
    const num = row.querySelector(".num");
    const at = START + i * DELAY;

    // 整行入场
    tl.fromTo(row,
      { opacity: 0, x: -60 },
      { opacity: 1, x: 0, duration: 0.5, ease: "power3.out" }, at);

    // 条形生长
    const finalWidth = (item.value / MAX) * 100;
    tl.fromTo(bar,
      { width: "0%" },
      { width: finalWidth + "%", duration: PER_ITEM, ease: "expo.out" }, at + 0.15);

    // 数字滚动（和条形同步）
    const counter = { v: 0 };
    tl.to(counter, {
      v: item.value, duration: PER_ITEM, ease: "expo.out",
      onUpdate() { num.textContent = counter.v.toFixed(1) + data.unit; },
    }, at + 0.15);
  });

  // 结尾：整体高亮当前第一名
  tl.to('[data-row="0"]', {
    scale: 1.02, filter: "brightness(1.3)", duration: 0.4, ease: "power2.out",
  }, START + data.items.length * DELAY + PER_ITEM);

  return tl;
}
```

### 商业化的关键：让它能被客户改

```bash
# 客户给你一个 CSV：
# 公司,营收
# 字节跳动,8635
# 腾讯,6090
# ...

# 你的脚本：
python csv_to_ranking.py data.csv --title "2026 中国互联网公司营收排行" --unit "亿元"
# → 输出 data.json → 自动渲染 → out.mp4
```

```python
# csv_to_ranking.py
import csv, json, sys, argparse

p = argparse.ArgumentParser()
p.add_argument("csv")
p.add_argument("--title", required=True)
p.add_argument("--unit", default="")
p.add_argument("--top", type=int, default=10)
a = p.parse_args()

rows = list(csv.DictReader(open(a.csv, encoding="utf-8-sig")))
key = list(rows[0].keys())

COLORS = ["#8b3dff", "#19d9cb", "#c879ff", "#ff6b9d", "#ffb347",
          "#7dd3fc", "#a3e635", "#fb923c", "#f472b6", "#94a3b8"]

items = []
for i, r in enumerate(sorted(rows, key=lambda x: float(x[key[1]]), reverse=True)[:a.top]):
    items.append({
        "name": r[key[0]],
        "value": float(r[key[1]]),
        "color": COLORS[i % len(COLORS)],
    })

json.dump({"title": a.title, "unit": a.unit, "items": items},
          open("data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"生成 {len(items)} 条数据 → data.json")
```

**这条流水线，你可以卖 5000/次的"数据视频定制"，边际成本接近零。**

---

## 项目 3：Shader 生成艺术（难度 ★★★）

**产出：** 一条 20s 的抽象视觉，纯 shader 生成，无任何素材。

**为什么做这个：** 涨粉利器。这类内容完播率极高（视觉抓人、没有信息负担），特别适合抖音。

### 一个"流体金属"shader（完整可用）

```glsl
precision highp float;

uniform vec2  u_res;
uniform float u_time;

/* ── 基础噪声 ── */
float hash(vec2 p){
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}
float noise(vec2 p){
  vec2 i = floor(p), f = fract(p);
  vec2 u = f*f*(3.0-2.0*f);
  return mix(mix(hash(i), hash(i+vec2(1,0)), u.x),
             mix(hash(i+vec2(0,1)), hash(i+vec2(1,1)), u.x), u.y);
}
float fbm(vec2 p){
  float v=0.0, a=0.5;
  for(int i=0;i<6;i++){ v+=a*noise(p); p=p*2.03+11.7; a*=0.5; }
  return v;
}

/* ── 域扭曲：让噪声"卷"起来，产生流体质感 ── */
vec2 warp(vec2 p, float t){
  float a = fbm(p * 1.2 + t * 0.15) * 6.28318 * 2.0;
  return p + vec2(cos(a), sin(a)) * 0.6;
}

void main(){
  vec2 uv = gl_FragCoord.xy / u_res;
  float aspect = u_res.x / u_res.y;
  vec2 p = (uv - 0.5) * vec2(aspect, 1.0) * 3.0;

  float t = u_time;

  /* 三层扭曲叠加，越扭越有机 */
  vec2 q = warp(p, t);
  q = warp(q * 1.4, t * 1.3);
  float n = fbm(q * 2.2 + t * 0.2);

  /* 用噪声当作"高度"，算梯度 → 伪造法线 → 伪造金属反射 */
  float e = 0.01;
  float h  = fbm(q * 2.2 + t * 0.2);
  float hx = fbm((q + vec2(e,0.0)) * 2.2 + t * 0.2);
  float hy = fbm((q + vec2(0.0,e)) * 2.2 + t * 0.2);
  vec3 normal = normalize(vec3((h - hx) / e, (h - hy) / e, 0.35));

  /* 一个假想光源 */
  vec3 lightDir = normalize(vec3(0.6, 0.8, 1.0));
  float diff = max(dot(normal, lightDir), 0.0);

  /* 环境反射：用视线反射方向去"采样"一个假天空 */
  vec3 viewDir = vec3(0.0, 0.0, 1.0);
  vec3 refl = reflect(-viewDir, normal);
  float sky = fbm(refl.xy * 2.0 + vec2(t * 0.1, 0.0));
  vec3 skyCol = mix(vec3(0.05,0.02,0.15), vec3(0.2,0.9,0.85), sky);

  /* 组合材质 */
  vec3 base   = vec3(0.12, 0.06, 0.28);
  vec3 metal  = mix(base, skyCol, pow(diff, 2.0) * 0.85);
  metal += pow(diff, 8.0) * 0.6;              /* 高光 */

  /* 边缘光（菲涅尔）：让轮廓发亮，立体感立刻出来 */
  float fresnel = pow(1.0 - abs(dot(normal, viewDir)), 3.0);
  metal += vec3(0.55, 0.25, 1.0) * fresnel * 0.8;

  /* 暗角 + 颗粒 */
  float vig = smoothstep(1.25, 0.25, length(uv - 0.5));
  metal *= mix(0.25, 1.0, vig);
  metal += (hash(gl_FragCoord.xy + floor(t*30.0)) - 0.5) * 0.035;

  gl_FragColor = vec4(metal, 1.0);
}
```

**这段代码里的三个"高级技巧"，值得单独讲一期：**

1. **域扭曲（Domain Warping）** — `warp(p)` 把噪声的采样坐标本身用噪声扭一下，是做出"流体/大理石/烟雾"的核心手法。
2. **法线伪造** — 用 `fbm` 当高度图，算梯度得当法线，就能把 2D 噪声变成"3D 曲面"。
3. **菲涅尔边缘光** — `pow(1 - dot(normal, viewDir), 3)`，让物体边缘发亮。**这是"看起来很贵"的秘密武器**，游戏引擎里标配。

---

# 第六部分 · 自媒体打法

技术讲完了，现在讲怎么变成粉丝。

## 6.1 账号定位（一句话说清）

**不要定位成"技术博主"。**

技术博主的天花板是 10 万粉（受众太窄）。你要定位成：

> **"用代码做视觉的人"** —— 观众不需要会代码，他们要看的是"原来这个好看的画面是这么来的"。

**三个层面的受众，对应三种内容：**

| 受众 | 占比 | 他们要什么 | 对应内容 |
|---|---|---|---|
| 普通观众 | 70% | 好看、神奇、"不明觉厉" | 成品展示、过程延时、效果对比 |
| 想学的人 | 25% | 能跟着做出来 | 教程、源码、步骤拆解 |
| 同行/客户 | 5% | 判断你水平 | 技术深度、案例复盘 |

**关键：70% 的内容要做给"不懂代码的人"看。** 如果你只发教程，粉丝永远是那 25%。

## 6.2 内容公式（每条视频都套这个）

```
3 秒钩子 + 15 秒惊艳 + 20 秒揭秘 + 5 秒 CTA
```

**3 秒钩子（决定完播率的 80%）**

三种有效钩子：

```
① 结果前置型：
   "这个画面，我没用任何素材，全部是代码算出来的。"
   （画面：直接上最惊艳的那一帧）

② 反差型：
   "设计师做这个要 3 天，我用了 40 行代码。"
   （画面：左边 AE 界面，右边代码编辑器）

③ 悬念型：
   "这条视频的每一帧，都是计算机现场算的。"
   （画面：粒子从无到有生成的过程）
```

**15 秒惊艳（展示成品）**

- 全屏、无字幕、只有画面 + BGM
- 这段必须是"最好看的部分"
- 不要解说，让画面说话

**20 秒揭秘（讲原理）**

- 分成 2–3 个"啊哈时刻"
- 每个时刻配一句"人话解释"
- 关键：**别讲代码语法，讲"思路"**

```
✗ "这里我用 fbm 叠加了五层噪声"
✓ "就是把随机数叠五层，一层比一层细，看起来就像云了"
```

**5 秒 CTA**

```
"源码在评论区，想要的下方留个言。"
"下期做这个效果，关注不迷路。"
```

## 6.3 30 期选题地图（直接排期）

按"难度递增 + 难度交替"排，避免连续三期都是硬核内容（掉完播）。

| 期 | 选题 | 类型 | 预估爆款率 |
|---|---|---|---|
| 01 | 我用代码做了个"能躺平"的网页 | 成品展示 | ★★★★★ |
| 02 | 40 行代码做出流动金属背景 | 教程 | ★★★★ |
| 03 | AE vs 代码：同一个效果谁快 | 对比 | ★★★★★ |
| 04 | 逐帧渲染：为什么我的视频不卡顿 | 原理 | ★★★ |
| 05 | 一条命令生成 100 条视频 | 效率 | ★★★★★ |
| 06 | 打字机效果，CSS 就能做 | 教程 | ★★★★ |
| 07 | Shader 入门：噪声是万能钥匙 | 教程 | ★★★ |
| 08 | 我把公司财报做成了动画 | 案例 | ★★★★ |
| 09 | 粒子系统：1100 个光点怎么不卡 | 技术 | ★★★ |
| 10 | 你的视频为什么"廉价"？三个色彩错误 | 干货 | ★★★★★ |
| 11 | 用 AI 写动画代码，能跑吗 | AI 实测 | ★★★★★ |
| 12 | 12 秒片头的节奏设计 | 拆解 | ★★★★ |
| 13 | 万人同时在线的视觉是怎么做的 | 概念 | ★★★★ |
| 14 | Canvas 性能红线：什么不能画 | 技术 | ★★★ |
| 15 | 一次渲染，三种画幅（横屏/竖屏/方图）| 效率 | ★★★★ |
| 16 | 生成艺术：让机器自己画画 | 视觉 | ★★★★★ |
| 17 | 我踩过的 7 个渲染坑 | 复盘 | ★★★★ |
| 18 | 用代码复刻 Apple 发布会视觉 | 挑战 | ★★★★★ |
| 19 | 数据可视化：排行榜动画 | 教程 | ★★★★ |
| 20 | 为什么我的字总是"不够高级" | 干货 | ★★★★★ |
| 21 | Three.js 入门：30 分钟做出 3D 场景 | 教程 | ★★★ |
| 22 | Blender + 代码：混合工作流 | 技术 | ★★★ |
| 23 | 我把 100 条视频的封面都自动化了 | 效率 | ★★★★ |
| 24 | 一个 shader 的 10 种变体 | 创意 | ★★★★ |
| 25 | 短视频片头模板，免费送 | 涨粉 | ★★★★★ |
| 26 | 代码动画能接什么单？报价公开 | 商业 | ★★★★★ |
| 27 | 我用 4 小时做完客户 3 天的活 | 案例 | ★★★★★ |
| 28 | 关于"AI 会取代设计师吗" | 观点 | ★★★★★ |
| 29 | 从 0 搭一套生产流水线 | 系统 | ★★★★ |
| 30 | 第一个月的复盘：数据全公开 | 复盘 | ★★★★★ |

**排期原则：**

- **每 3 期必有一条"纯视觉"**（第 1/16 期类型）—— 拉新用
- **每 5 期必有一条"商业/观点"**（第 26/28 期类型）—— 立人设、接单
- **教程期不要连续超过 2 期** —— 掉完播率

## 6.4 单条视频的完整分镜模板

以"40 行代码做出流动金属背景"为例：

| 秒 | 画面 | 口播/字幕 | 技术动作 |
|---|---|---|---|
| 0–3 | 成品全屏播放（最惊艳的一段） | "这个流动的金属，全部是代码算的" | — |
| 3–6 | 切到代码编辑器，快速滚动 | "只有 40 行" | 加速滚动 |
| 6–10 | 分屏：左边代码，右边效果 | "核心就一个东西：噪声" | 高亮 `fbm` 函数 |
| 10–16 | 全屏演示：噪声从 1 层到 5 层 | "一层是雪花，五层就是云" | 参数递增 |
| 16–24 | 全屏演示：加上"扭曲" | "把噪声的坐标也用噪声扭一下" | 参数切换 |
| 24–32 | 全屏演示：加上"假法线" | "假装它是个 3D 曲面，算光照" | 开关切换 |
| 32–38 | 成品再放一遍 | "就是这样" | — |
| 38–42 | 结束卡 + 关注引导 | "源码在评论区" | — |

**这个模板的复用性：** 换成"粒子""故障字""3D 文字"都是同一套骨架。**做 3 条之后，你就有了一条"生产流水线"。**

## 6.5 口播稿模板（填空即可）

```
【钩子 · 3s】
{一句反常识的话}

【建立期待 · 5s】
{说明这条视频会让你看到什么}
{不承诺"学会"，承诺"看懂"}

【主体 · 25s】
第一层：{最简单的概念，用一个比喻}
第二层：{加一个变量，效果变了}
第三层：{再加一个变量，成了}

【惊喜收尾 · 5s】
{成品再放一遍}
{一句"原来这么简单"的感叹}

【CTA · 4s】
{具体动作：评论区留言关键词 / 关注看下期}
```

**填好的实例：**

```
【钩子】
这个流动的金属，我没有用任何素材。

【期待】
接下来 40 秒，你会看到它是怎么从一行数学公式变成这样的。

【主体】
先看这个——随机数。
（画面：纯噪声）
它是雪花。
把随机数叠五层，一层比一层细——
（画面：fbm）
它变成云了。
现在做一件奇怪的事：把"坐标"也用噪声扭一下。
（画面：域扭曲）
它就流起来了。
最后一步，骗一下你的眼睛：假装这是一张 3D 曲面，算光照。
（画面：法线 + 高光）
金属。

【收尾】
四十行。没有素材，没有 AE。

【CTA】
源码我放评论区了。下期做粒子。
```

## 6.6 发布矩阵与节奏

**一鱼多吃（一条内容，五个平台）：**

| 平台 | 版本 | 时长 | 发布时机 |
|---|---|---|---|
| 抖音 | 竖屏精简版 | 30–45s | 晚 8–10 点 |
| B站 | 横屏完整版 | 5–8min | 周末下午 |
| 小红书 | 图文（分镜图 + 步骤） | 9 图 | 早 9 点 |
| 视频号 | 竖屏 | 60s | 晚 9 点 |
| 公众号/掘金 | 图文长文（完整代码） | — | 周三 |

**涨粉节奏表（前 90 天）：**

| 阶段 | 目标 | 内容策略 | 更新频率 |
|---|---|---|---|
| 0–30 天 | 破 500 粉 | 纯视觉 + 效率类（最容易爆） | 日更 |
| 30–60 天 | 破 3000 粉 | 加入教程 + 对比（建立专业度） | 2 天 1 条 |
| 60–90 天 | 破 1 万粉 | 加入案例 + 商业（开始接单） | 3 天 1 条 |
| 90 天后 | 冲 10 万 | 系列化（做成"课"的感觉） | 周更精品 |

**关键指标（每天看这三个就够）：**

1. **3 秒完播率** → 低于 40% 说明钩子不行
2. **完播率** → 低于 25% 说明节奏有问题
3. **互动率**（点赞+评论 / 播放）→ 低于 3% 说明内容没"钩住"

**不要看的指标：** 播放量（前期完全没参考价值，算法在测你的内容，波动极大）。

---

# 第七部分 · 生产引擎

前六部分讲的是「怎么做一条片子」。这一部分讲的是「怎么每周做五条，一年不断」。

差别在哪：**单条片子靠灵感，持续产出靠系统。** 灵感会枯竭，系统不会。

这条系统现在就在你机器上，四个命令跑完一期。

## 7.1 引擎长什么样

一句话：**一个页面，四个模板，参数决定出什么片。**

```
aca/
├── index.html              ← 唯一的页面 永远不改
├── src/
│   ├── core/util.js        ← 工具 确定性随机 拆字 等字体
│   ├── core/stage.js       ← 画幅  ?r=16x9 9x16 3x4 1x1
│   ├── glsl.js             ← 图层0 shader 背景（所有模板共享）
│   ├── particles.js        ← 图层1 粒子（所有模板共享）
│   └── main.js             ← 加载器 按 ?t= 找模板 按 ?ep= 读内容
├── templates/              ← 模板库 加一个文件就多一种片子
│   ├── opening.js          ← 片头
│   ├── comparison.js       ← 左右对比
│   ├── ranking.js          ← 数据排行榜
│   └── steps.js            ← 分步揭秘
├── episodes/ep01.json      ← 一期的内容与配置
├── scripts/ep01_xxx.txt    ← 一期的口播稿
├── content/topics.json     ← 30 期排期表
├── content/ep01.build.json ← 打包产物 页面读这个
└── engine/
    ├── render_frames.py    ← 逐帧渲染器
    ├── layout_check.py     ← 版式自检 2 秒出结果
    ├── style_check.py      ← 口播稿文风自检 12 项
    └── build.py            ← 一键生产
```

**三个 URL 参数就是全部控制面：**

```bash
http://127.0.0.1:8899/?r=9x16&t=steps&ep=content/ep02.build.json
                        └─画幅─┘ └模板┘ └──────内容──────┘
```

不带参数也能跑，每个模板自带 demo 内容，方便改模板时看效果：

```bash
http://127.0.0.1:8899/?r=16x9&t=comparison    # 看对比模板的演示
```

## 7.2 四个模板，对应四种内容结构

选模板不是看内容长短，是看**这条片子靠什么留住人**。

| 模板 | 留人机制 | 用在哪 | copy 字段 |
|---|---|---|---|
| `opening` | 视觉冲击 | 成品展示、片头、纯视觉拉新 | `kicker` `lines` `subline` `huds` |
| `comparison` | 量级对撞 | 代码 vs 设计、优化前后、报价对比 | `kicker` `title` `left` `right` `verdict` |
| `ranking` | 排名悬念 | 数据排行、报价公开、复盘数据 | `kicker` `title` `unit` `note` + `data.items` |
| `steps` | 逐层揭秘 | 教程、原理、复盘、流程 | `kicker` `title` `steps` `result` |

**判断口诀：**

```
观众看完会说「卧槽这什么」 → opening
观众看完会说「凭什么快这么多」 → comparison
观众看完会说「第一是谁」     → ranking
观众看完会说「原来是这么回事」→ steps
```

写 `episode.json` 的时候，`copy` 里每个字段都能直接看 `templates/xxx.js` 里的 `demo` 抄格式。

**`ranking` 的 `data.items` 是唯一需要外部数据的模板：**

```json
{
  "copy": { "kicker": "PRICE LIST", "title": "代码动画接单报价", "unit": "元", "note": "2026 年实测成交价" },
  "data": {
    "items": [
      { "name": "竖屏片头 15 秒", "value": 800, "color": "#8b3dff" },
      { "name": "数据榜单 30 秒", "value": 3000, "color": "#19d9cb" },
      { "name": "整片定制 60 秒", "value": 8000, "color": "#c879ff" }
    ]
  }
}
```

条数 3–6 条最佳。超过 6 条，手机屏幕上字号会小到看不清，这时候拆成两期。

## 7.3 文风自检：把「什么算好稿子」变成可执行的判据

这是整套系统里最值钱的一个文件。**它让「写得好不好」从主观感觉变成 12 个数字。**

```bash
/d/Python/python engine/style_check.py scripts/ep02_metal.txt
```

输出是 12 项判定，每项带实测值和修法。核心基线（短视频，不是长视频）：

| 项 | 基线 | 为什么是这个数 |
|---|---|---|
| 篇幅 | 110–340 字 | 中文口播 3.8–5.2 字/秒，对应 25–75 秒 |
| 中位句长 | 9–23 字 | 短视频比长视频快，长视频基线是 27 字 |
| ≤8 字短句占比 | ≤48% | 全篇短句 = 没有重点，像念要点 |
| >28 字长句占比 | ≤28% | 口播念不动，观众听不出层次 |
| 气口间隔 | ≤14 字 | 没有换气点的地方念出来是一团 |
| 数字密度 | 每百字 1.5–7 个 | 技术内容没数字等于没证据 |
| 量级对撞 | ≥2 处 | 观众不为技术付费，只为「省了多少」买单 |
| 第一人称 | ≥3 次 | 立人设的唯一抓手是「我亲手做过」 |
| 转折密度 | 每 3.5–13 句一次 | 太稀观众划走，太密像换话题 |

**重点看这四项，它们直接决定完播率：**

### 3 秒钩子

首句必须 ≤24 字，且命中四类之一：

```
结果前置  「这个画面，我一帧素材都没用」
反差      「设计师收我三千，我用四十行」
悬念      「每一帧都是计算机现场算的」
反常识    「不用装任何软件，打开就能玩」
```

首句出现「大家好」「家人们」直接判 FAIL。前 3 秒是算法判定的黄金位，用来打招呼等于把钱扔了。

### 禁用词

七类，命中即 FAIL：

```
互联网黑话  赋能 抓手 闭环 底层逻辑 降维打击 颗粒度
空喊吹捧    封神 颠覆一切 未来已来 王炸 天花板 炸裂
恐慌贩卖    人类要完 细思极恐 要被取代了 失业潮
讲解套话    众所周知 综上所述 话不多说
寒暄称呼    大家好 家人们 宝子们 兄弟们
论文腔      首先 其次 第一点 综上
裸CTA       记得点赞关注哦 关注不迷路 一键三连哦
```

### 术语人话化

检出 22 个技术术语（GLSL / shader / fbm / 关键帧 / 噪声 / 渲染 / 缓动 …），每个都必须在 22 字内被人话解释，或者前面 60 字内出现过它的同义词。

```
✗ 这里我用 fbm 叠加五层噪声
✓ 就是把随机数叠五层 一层比一层细 看起来就像云
```

这条卡得最狠，也最有用。**70% 的观众在你的第一个术语处划走。**

### 结尾质量

收束句 ≤28 字，且人称必须是「你」或「我们」。同时禁止两种结尾：

```
✗ 复述知识点   「今天我们讲了噪声、扭曲和法线」
✗ 宏大空话     「未来已来，让我们共同期待」
```

正确的结尾只回答一个问题：**你和我各自站在哪里。**

## 7.4 版式自检：改完 CSS 不用渲视频

```bash
/d/Python/python engine/layout_check.py 9x16 steps
/d/Python/python engine/layout_check.py 16x9 comparison --time 7
```

直接用 `getBoundingClientRect()` 量 DOM，**2 秒出结果**，不用渲一遍视频再看。

它查三件事：

1. **溢出** —— 元素超出画布（容差 1.2%，给镜头推近留空间；`overflow: hidden` 的容器不算）
2. **文本重叠** —— 两个字符块面积重叠超过 42% 就报
3. **占宽比** —— 超过 88% 标「偏宽」，超过 96% 标「溢出风险」

**别用截图猜像素。** 我一开始用像素分析测标题宽度，结果被背景 shader 高光和粒子的白色核心干扰，测出一堆假数据。DOM 量出来是多少就是多少。

四个模板 × 四种画幅 = 16 个组合，现在全部通过：

```bash
for T in opening comparison ranking steps; do
  for R in 16x9 9x16 3x4 1x1; do
    N=$(/d/Python/python engine/layout_check.py $R $T --time 8 2>&1 | grep -c "^\[x\]")
    echo "$T/$R 问题=$N"
  done
done
```

期望输出 16 行全是 `问题=0`。

## 7.5 三十期排期表

`content/topics.json` 里躺着一张 30 期排期，对着你的技术栈排的（Vue3+UniApp / SpringBoot 3 / Python Agent-RAG / 代码动画）。

```bash
/d/Python/python engine/build.py list
```

```
期     状态      模板          爆款    标题
1     已出片     opening     ***** 我用代码做了个能躺平的网页
2     已出片     steps       ***** 四十行代码做出流动金属
3     已出片     comparison  ***** 设计师三天 vs 我四十行
4     待做      steps       ****  逐帧渲染：为什么我的视频不卡顿
...
共 30 期  已出片 3 期  待做 27 期
```

**排期三条硬规矩（写在 topics.json 的 `_rules` 里）：**

1. 每 3 期必须有一条纯视觉（`opening`）—— 用来拉新
2. 每 5 期必须有一条商业或观点（`comparison` / `ranking`）—— 用来立人设、接单
3. 教程类（`steps`）不要连续超过 2 期 —— 掉完播

**为什么这 30 期能撑起百万粉：** 它覆盖了你三条商业线的全部弹药。

| 内容类型 | 期数 | 作用 |
|---|---|---|
| 纯视觉（1/16/18/24/25） | 5 条 | 涨粉主力，完播率最高 |
| 教程原理 | 12 条 | 建立专业度，沉淀长尾搜索 |
| 技术深度（13/21/22） | 3 条 | 证明你是全干工程师，不是只会做动画 |
| 商业观点（26/27/28/30） | 4 条 | 接单 + 立人设，转化率最高 |

## 7.6 一键生产：一期视频的完整流程

### 第一步 起工程

```bash
/d/Python/python engine/build.py list
```

### 第二步 生成新一期骨架

```bash
/d/Python/python engine/build.py new ep04
```

它会从 `topics.json` 读出 ep04 的模板（`steps`）和钩子类型，生成 `episodes/ep04.json`。

### 第三步 填内容

编辑 `episodes/ep04.json` 的 `copy` 字段。格式抄 `templates/steps.js` 里的 `demo`。

然后写口播稿 `scripts/ep04.txt`。

### 第四步 自检

```bash
/d/Python/python engine/build.py check ep04
```

会跑两道关：文风自检（12 项）+ 版式自检（四种画幅）。**任一 FAIL 就停在原地，不会渲出废片。**

### 第五步 出片

```bash
/d/Python/python engine/build.py render ep04 --ratio 9x16 16x9
```

产出：

```
out/ep04_9x16.mp4          竖屏 1080×1920  发抖音
out/ep04_16x9.mp4          横屏 1920×1080  发 B 站
out/ep04_9x16_cover.png    第 3 秒那一帧 当封面
```

### 想一步到位

```bash
/d/Python/python engine/build.py all ep04 --ratio 9x16 16x9
```

`check` 通过才渲，不通过直接停（加 `--force` 可以强行渲）。

### 5 条命令速查

```bash
build.py list                          # 看排期
build.py new ep05                      # 建骨架
build.py check ep05                    # 两道自检
build.py render ep05 --ratio 9x16      # 出片
build.py all ep05 --ratio 9x16 16x9    # 自检 + 出片
```

## 7.7 给模板加第五种结构

`steps` 是在 `comparison` 之后加的，加一个模板只要三步，二十分钟。

**第一步：写 `templates/xxx.js`**

```js
(function (global) {
  "use strict"
  const NF = global.NF

  NF.util.injectStyle("xxx", `
    /* 只写这个模板自己的 CSS 背景层和字体原子类都在 index.html 里 */
  `)

  NF.register("xxx", {
    id: "xxx",
    duration: 12,
    demo: { copy: {}, data: {} },      // 不带 ep 参数时显示这个
    build(ctx) {
      // ctx = { host, copy, data, stage, duration, veil, grid }
      // 自己往 ctx.host 里 appendChild
      const tl = gsap.timeline({ paused: true })
      // ... 编排动画
      return {
        timeline: tl,
        layers: {
          bg(t) { return NF.util.clamp01(t / 1.3) },   // 背景强度曲线
          fx(t) { return NF.util.clamp01(t / 1.3) }    // 粒子强度曲线
        }
      }
    }
  })
})(window)
```

**第二步：在 `index.html` 引入，顺序在 `main.js` 之前**

```html
<script src="templates/xxx.js"></script>
<script src="src/main.js"></script>
```

**第三步：自检**

```bash
/d/Python/python engine/layout_check.py 16x9 xxx --time 8
/d/Python/python engine/layout_check.py 9x16 xxx --time 8
```

**写模板时五条铁律（违反任何一条都会渲出坏片）：**

```
1. 禁止 requestAnimationFrame  播放由引擎 seek 驱动
2. 禁止 Math.random            用 NF.util.mulberry32(seed)
3. 禁止 performance.now        时间只能来自传入的 t
4. timeline 必须 paused: true  否则引擎没法逐帧定位
5. 字号用 min(高比例, 宽比例)   单用一边 竖屏必溢出
```

第 5 条最容易翻车。竖屏 1080 宽，如果字号只按高度算，172px 的标题会跑到 1700px 宽，溢出 60%。正确写法：

```css
.headline { font-size: min(calc(var(--stage-h) * 0.159), calc(var(--stage-w) * 0.135)); }
```

横屏 `min(172, 259)` → 172px；竖屏 `min(305, 146)` → 146px。一套公式，四种画幅都对。

## 7.8 这轮修掉的四个真 bug

写模板引擎的时候踩到的，都记下来，你会再遇到。

**bug 1：图层没初始化，渲出来只有背景网格**

`scene.js` 里漏了 `init()` 调用，两个 Canvas 图层根本没起来。现象是画面 69% 非黑、有网格、但完全没粒子没 shader。

诊断命令：

```bash
/d/Python/python engine/diag.py
# glErr: 0        ← WebGL 正常
# t=6s 非黑 84.8% ← 图层有输出
```

**bug 2：PNG 截图 1727ms/帧，实际绘图只要 9.9ms**

渲染慢 8 倍，元凶是 Playwright 的 `page.screenshot()`。修法：改用 CDP 的 `Page.captureScreenshot` 加 `optimizeForSpeed`，261ms/帧。

**bug 3：`createRadialGradient` 每帧新建 1100 个**

Canvas 最经典的性能杀手。改成预渲染光晕贴图 + `drawImage`，单帧从 40ms 降到 2ms。

**bug 4：`flex: 1 1 0` 把竖屏面板压扁**

竖屏纵向空间不足，`flex: 1 1 0` 把两个对比面板压成 125px 高，内容全被 `overflow: hidden` 裁掉，标签跑到框外。改成 `flex: 0 0 auto` + 固定高度。

**这类 bug 的共同特征：** 横屏正常，竖屏出问题。所以在验收清单里，**竖屏必须单独测**。

## 7.9 你的验收清单（每条片子发之前跑一遍）

```bash
# 1 文风
/d/Python/python engine/style_check.py scripts/epXX.txt --strict
#    期望 FAIL 0  WARN 0

# 2 版式（四种画幅）
/d/Python/python engine/build.py check epXX
#    期望 四行 [ok]

# 3 出片
/d/Python/python engine/build.py render epXX --ratio 9x16 16x9

# 4 校验帧数
ffprobe -v error -select_streams v:0 \
  -show_entries stream=nb_frames,r_frame_rate,width,height \
  -of default=nw=1 ../out/epXX_9x16.mp4
#    期望 nb_frames=720  r_frame_rate=60/1  1080x1920

# 5 抽三帧看画面
ffmpeg -y -v error -ss 1 -i ../out/epXX_9x16.mp4 -frames:v 1 out/c1.png
ffmpeg -y -v error -ss 6 -i ../out/epXX_9x16.mp4 -frames:v 1 out/c6.png
ffmpeg -y -v error -ss 11 -i ../out/epXX_9x16.mp4 -frames:v 1 out/c11.png
```

**人工三问（脚本查不出来的）：**

```
① 把开头换到任何一条同类视频，还能用吗？能用 → 推翻重写
② 结尾在复述知识点吗？是 → 改成回答「你和我各自站在哪里」
③ 全稿有没有一句在嘲笑同行或吓唬观众？有 → 删掉
```

## 7.10 视觉片在整条视频里的位置

这里有个必须讲清楚的事，否则你第一次用就会困惑：

**12 秒成片 ≠ 整条视频。**

`build.py` 渲出来的是 12 秒的**视觉段**，口播稿是 40 秒的**声音段**。两者不是 1:1 对齐的，它们在剪辑里各自承担不同任务：

| 段落 | 时长 | 素材来源 | 干什么 |
|---|---|---|---|
| 3 秒钩子 | 0–3s | **12 秒视觉片的前 3 秒** | 决定 80% 完播 |
| 15 秒惊艳 | 3–18s | **12 秒视觉片循环一次半** | 让画面说话，不放字幕 |
| 20 秒揭秘 | 18–38s | **屏幕录制代码编辑器** | 讲清三层原理 |
| 5 秒 CTA | 38–43s | **静止画面 + 字幕** | 给具体动作 |

**所以 12 秒视觉片的用法是：开场放一遍，讲原理的时候当背景再来一遍（降亮度压到 40%）。** 不要试图把 40 秒口播塞进 12 秒画面里，那会变成 PPT 朗读。

**如果你想要「口播和画面严格同步」的版本**（比如做纯视觉无口播的抖音条），把 `episode.json` 的 `duration` 改成你要的秒数，`copy` 里的内容按时间轴分段填就行：

```json
{ "duration": 30 }
```

模板里的时间轴是按固定节奏写死的（`steps` 是每步间隔 1.6 秒），改 `duration` 只影响结尾压暗和呼吸，不影响步骤节奏。要改步骤节奏得改模板里的 `STEP_GAP`。

## 7.11 产能账

跑完这套系统之后，一期的真实工时：

| 环节 | 时间 |
|---|---|
| 选题（排期表里直接拿） | 0 分钟 |
| 写口播稿 + 过自检 | 25 分钟 |
| 填 `episode.json` 的 copy | 10 分钟 |
| 自检 + 出片（脚本跑） | 6 分钟 |
| 录制口播 / 剪辑拼接 | 30 分钟 |
| **合计** | **约 70 分钟** |

一天两条，一周十小时。**这是 30 期排期能在两个月内跑完的底气。**

跑完之后你手上会有：

```
30 条成片（9:16 + 16:9 各一份）
30 张封面
30 份过了自检的口播稿
1 套能复用到明年今天的模板引擎
```

---

# 附录 A · 环境安装（Windows 从零开始）

按顺序执行，全程可复制粘贴。

## A.1 必装三件套

```bash
# 1. Node.js（必须 22+，HyperFrames 的硬要求）
#   下载 LTS：https://nodejs.org/
node -v      # 期望 v22.x 或更高

# 2. Python 3.10+
python --version
pip --version

# 3. FFmpeg（渲染的核心，必须加到 PATH）
ffmpeg -version
```

**FFmpeg 在 Windows 上的安装（最容易卡住的一步）：**

```powershell
# 用 winget 一条命令（推荐）
winget install Gyan.FFmpeg

# 装完重开终端，验证：
ffmpeg -version
# 如果提示"不是内部或外部命令"：
# 手动把 FFmpeg 的 bin 目录加到系统环境变量 PATH
```

## A.2 Python 依赖

```bash
pip install playwright pillow
python -m playwright install chromium
```

### A.2.1 这里有两个必踩的坑，先看再装

**坑 1：机器上不止一个 Python**

`which -a python` 一敲你就明白了 —— Windows 上经常同时存在三四个：

```
/c/Users/xxx/.workbuddy/binaries/python/versions/3.13.12/python   ← 某个工具自带的
/d/Python/python                                                  ← 你自己装的
/c/Users/xxx/AppData/Local/Microsoft/WindowsApps/python           ← 商店占位符，纯坑
```

`pip install` 装进了 A 那个 Python，`python xxx.py` 用的是 B 那个 —— 于是报
`ModuleNotFoundError: No module named 'playwright'`。

**修法：别猜，先定位。**

```bash
# 找出哪个 Python 真的有 playwright
for p in $(which -a python python3); do
  echo -n "$p → "
  "$p" -c "import playwright; print('OK')" 2>/dev/null || echo "no"
done
```

**输出里带 `OK` 的那个，就是你要用的。** 然后在后面所有命令里写全路径：

```bash
/d/Python/python engine/render_frames.py ...
```

工程里的 `run.sh` 已经固化了这个路径（`PY="${PY:-/d/Python/python}"`），换机器只改这一行。

**坑 2：playwright 包和浏览器二进制版本对不上**

```
playwright._impl._errors.Error: BrowserType.launch: Executable doesn't exist at
...\ms-playwright\chromium_headless_shell-1234\chrome-headless-shell-win64\chrome-headless-shell.exe
```

你机器上明明装了 `chromium_headless_shell-1255`，但 playwright 要 `1234`。
升级过 Python 环境、或者换了个 Python 用，就会出现这个。

**两种修法，选第二种：**

```bash
# 修法一：补装浏览器（会再下几百 MB）
/d/Python/python -m playwright install chromium

# 修法二（工程里已实现）：让它自己找现成的
```

`render_frames.py` 里的 `find_chromium()` 会扫描 `%LOCALAPPDATA%\ms-playwright`，
按版本号降序找第一个可用的 `chrome-headless-shell.exe`，没有就退回完整 `chrome.exe`。
**版本不匹配不再是错误，只是个提示。** 启动时会打印实际用的是哪个：

```
[engine] chromium: ...\chromium_headless_shell-1255\chrome-headless-shell-win64\chrome-headless-shell.exe
```

## A.3 HyperFrames（可选，但强烈建议）

```bash
# 不用全局安装，npx 直接用
npx --yes hyperframes@latest --version
# 期望输出类似 0.10.15
```

## A.4 验证环境（一条命令跑完）

```bash
# 把 PY 换成 A.2.1 里带 OK 的那个
PY=/d/Python/python

$PY --version && ffmpeg -version | head -1 && node -v && \
$PY -c "import playwright, PIL; print('deps ok')" && \
$PY engine/layout_check.py 16x9
```

最后一行能打出「版式无溢出」= 整条链路通了（Python、playwright、Chromium、页面都能跑）。

---

# 附录 B · 命令速查

## B.1 起本地服务（每次开工第一条）

```bash
/d/Python/python -m http.server 8899 --bind 127.0.0.1
```

> 为什么必须起服务而不是双击 HTML：`file://` 协议下 Canvas 会污染、字体加载受限、WebGL 纹理可能跨域。**永远用 http。**

## B.2 渲染视频（首选 run.sh）

工程里有一个 `run.sh`，把「找 Python / 找 Chromium / 起服务器 / 清帧 / 渲染 / 验帧数」全串起来了。**日常用这个，别手敲长命令。**

```bash
./run.sh                          # 12s 横屏 1920×1080
./run.sh 9x16                     # 12s 竖屏 1080×1920（抖音）
./run.sh 3x4 6                    # 6s 小红书版 1080×1440
./run.sh 1x1 5                    # 5s 方图 1080×1080（封面/朋友圈）
./run.sh 16x9 12 ../out/final.mp4 # 指定画幅、时长、输出路径
PY=/d/Python/python ./run.sh      # 换 Python

# 环境变量可调
FPS=30 CRF=20 PORT=8900 ./run.sh 9x16 12
```

输出默认是 `../out/ai_code_animation_<画幅>_<月日_时分>.mp4`，帧目录带时间戳（`out/frames_9x16_1206_2048`）—— 这样每次渲染独立，不会被上一次的残帧污染，也就能做 md5 对比。

### 一套代码出四种画幅（关键设计）

不需要维护四份 HTML。`index.html` 的 `head` 里有个 10 行的内联脚本读 URL 参数：

```js
// index.html 顶部（CSS 之前）
var M = { "16x9":[1920,1080], "9x16":[1080,1920], "3x4":[1080,1440], "1x1":[1080,1080] };
var r = new URLSearchParams(location.search).get("r") || "16x9";
window.STAGE = { w: M[r][0], h: M[r][1], ratio: r };
document.documentElement.style.setProperty("--stage-w", M[r][0] + "px");
document.documentElement.style.setProperty("--stage-h", M[r][1] + "px");
```

CSS 里所有硬编码尺寸都换成变量，字号用 `min()` 取两个比例里的小值：

```css
/* 横屏 1920×1080 → min(172, 259) = 172px
   竖屏 1080×1920 → min(305, 146) = 146px（受宽度限制，否则 9 字符标题放不下） */
.headline { font-size: min(calc(var(--stage-h) * 0.159), calc(var(--stage-w) * 0.135)); }
.hud      { font-size: min(calc(var(--stage-h) * 0.0139), calc(var(--stage-w) * 0.0166)); }
.hud.tl   { top: calc(var(--stage-h) * 0.0537); left: calc(var(--stage-w) * 0.0375); }
```

**为什么必须用 `min(高度比例, 宽度比例)`：**

| 画幅 | 按高度算 | 按宽度算 | 取小值 | 结果 |
|---|---|---|---|---|
| 16x9 | 172px | 259px | 172px | 标题占宽 53%，舒服 |
| 9x16 | 305px | 146px | 146px | 标题占宽 80%，刚好 |
| 3x4 | 229px | 146px | 146px | 同竖屏 |

只按高度算，竖屏会炸成 305px —— 9 个字符的 "ANIMATION" 要 1700px 宽，直接溢出画面 60%。

### 版式自检（改完 CSS 先跑这个，2 秒出结果）

```bash
/d/Python/python engine/layout_check.py 16x9
/d/Python/python engine/layout_check.py 9x16
```

它用 `getBoundingClientRect()` 读每个元素的真实位置和尺寸，直接告诉你哪个元素溢出了：

```
画幅 9x16  1080×1920
元素                        x       y       宽      高     字号
#root                     0       0    1080   1920    16px
.headline                55     693     970    310  146.16px
标题分行（每行必须 ≤ 1015px 才算安全）
  行0 AI CODE        宽   576.5px  占  53.4%   OK
  行1 ANIMATION      宽   861.8px  占  79.8%   OK
[ok] 版式无溢出
```

**这比看截图猜像素靠谱得多。** 我一开始用像素分析判断文字宽度，结果被背景 shader 的高光和粒子的白色核心干扰，量出一堆假数据 —— DOM 是多少就是多少。

### 手动跑渲染器（需要细调参数时）

```bash
# 完整渲染
/d/Python/python engine/render_frames.py \
  --url "http://127.0.0.1:8899/?r=16x9" \
  --fps 60 --duration 12 \
  --out out/frames \
  --video ../out/main.mp4 --crf 16

# 只渲一小段测试（超实用！改完代码先渲 1 秒看效果）
/d/Python/python engine/render_frames.py \
  --url "http://127.0.0.1:8899/?r=9x16" \
  --fps 60 --duration 1.0 --width 1080 --height 1920 \
  --out out/test --video ../out/test.mp4

# 带背景音乐
/d/Python/python engine/render_frames.py \
  --url "http://127.0.0.1:8899/?r=16x9" \
  --fps 60 --duration 12 \
  --out out/frames --video ../out/main.mp4 \
  --audio assets/audio/bgm.m4a
```

⚠️ `--width/--height` 必须和 URL 里的 `?r=` 对上。viewport 决定截图尺寸，`?r=` 决定页面里的 CSS 布局和 canvas 分辨率 —— 两个不一致就会出现「布局是竖屏的、截图是横屏的」这种诡异画面。

## B.3 HyperFrames 三条命令

```bash
npx hyperframes init my-video            # 建项目
npx hyperframes preview                  # 预览（拖动时间轴）
npx hyperframes render --output out.mp4  # 渲染

# 常用参数
#   --fps 60                  帧率
#   --format mp4|webm|mov|gif|png-sequence
#   --quality draft|looks|delivery
#   --crf 16                  画质（越低越好，16 是"能发"的甜点）
#   --start 3 --end 8         只渲某一段
```

## B.4 视频处理

```bash
# 检查成片（帧数对不对）
ffprobe -v error -select_streams v:0 \
  -show_entries stream=nb_frames,r_frame_rate,width,height \
  -of default=nw=1 out/main.mp4

# 转 H.264（兼容性最好，微信/网页都能播）
ffmpeg -i in.mp4 -c:v libx264 -crf 20 -preset medium \
  -pix_fmt yuv420p -movflags +faststart out.mp4

# 提取音频
ffmpeg -i in.mp4 -vn -c:a aac -b:a 192k out.m4a

# 加背景音乐
ffmpeg -i video.mp4 -i bgm.m4a -c:v copy -c:a aac -shortest out.mp4

# 抽帧做封面（第 3 秒）
ffmpeg -ss 3 -i in.mp4 -frames:v 1 cover.png

# 生成 GIF（做预览图）
ffmpeg -i in.mp4 -vf "fps=15,scale=640:-1:flags=lanczos" -loop 0 out.gif

# 拼接多段
printf "file 'a.mp4'\nfile 'b.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy merged.mp4
```

## B.5 确定性验证

```bash
# 渲两次，比对哈希（必须一致）
python engine/render_frames.py ... --video a.mp4
python engine/render_frames.py ... --video b.mp4
md5sum a.mp4 b.mp4              # Linux / Git Bash
certutil -hashfile a.mp4 MD5    # Windows CMD
```

---

# 附录 C · 排错表

这张表是你的"救命文档"，90% 的坑都在这。

## C.1 渲染出来是黑屏 / 空白

| 可能原因 | 怎么查 | 怎么修 |
|---|---|---|
| 图层没初始化 | 控制台执行 `window.GLLayer.ready` | 补 `init()` 调用（**我踩过这个**）|
| WebGL 不可用 | `document.createElement('canvas').getContext('webgl')` | 加 `--enable-unsafe-swiftshader` 启动参数 |
| 时间轴没注册 | `window.__timelines` 是不是 `undefined` | 检查 `window.__timelines["main"] = tl` 那行 |
| GSAP 没加载 | 控制台 `typeof gsap` | 本地化 gsap，别用 CDN |
| seek 到了错误时间 | `window.__timelines.main.time()` | 检查 `t = f / fps` 算对没 |

**一句话诊断脚本（存下来，出问题先跑它）：**

```python
page.evaluate("""() => ({
  gsap: typeof gsap,
  timeline: !!(window.__timelines && window.__timelines['main']),
  renderAt: typeof window.__renderAt,
  glReady: !!(window.GLLayer && window.GLLayer.ready),
  fxReady: !!(window.ParticleLayer && window.ParticleLayer.ready),
  webgl: (function(){ var c=document.createElement('canvas'); return !!c.getContext('webgl'); })(),
})""")
```

## C.2 帧数不对（少了 / 多了）

```bash
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames -of default=nw=1 out.mp4
```

| 现象 | 原因 | 修法 |
|---|---|---|
| 少几帧 | 最后一帧没截到 | `duration * fps` 用 `round` 不用 `floor` |
| 多几帧 | ffmpeg 的 `-framerate` 和实际不符 | 检查 PNG 文件名是否是 5 位补零 |
| 一半是黑的 | 截图目录里有旧帧残留 | 渲染前清空 `out/frames` |

## C.3 画面"抖动" / "跳帧"

**90% 是这三个原因：**

1. **页面里还有 rAF 循环** → 搜 `requestAnimationFrame`，全删
2. **用了 `Math.random()`** → 换 seeded PRNG
3. **用了 `performance.now()`** → 换成传入的 `t`

```bash
# 一键搜出所有污染源
grep -rn "requestAnimationFrame\|Math.random\|performance.now\|Date.now" src/
```

**期望输出：空。** 只要这几行还在，你的片子就不可能确定性。

## C.4 字体不对 / 变默认字体

```python
# Playwright 里在渲染前等字体
page.goto(url)
page.evaluate("() => document.fonts.ready.then(() => true)")
```

**彻底解决：字体 base64 内嵌。**

```bash
# woff2 → base64
base64 -w 0 myfont.woff2 > font.b64
```

```css
@font-face {
  font-family: "MyFont";
  src: url("data:font/woff2;base64,<把 font.b64 的内容贴这里>") format("woff2");
}
```

## C.5 中文显示成方块

系统没有中文字体。Windows 上一般有"微软雅黑"，写全字体栈：

```css
font-family: "Inter", "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
```

Docker / Linux 环境要装字体：

```dockerfile
RUN apt-get update && apt-get install -y fonts-noto-cjk
```

## C.6 渲染特别慢

| 原因 | 修法 |
|---|---|
| `createRadialGradient` 每帧新建 | 预渲染成贴图，用 `drawImage` |
| `filter: blur()` 大面积使用 | 改成预渲染模糊图 / 降低 blur 半径 |
| `shadowBlur` | 完全删掉，用贴图替代 |
| 粒子数量 > 3000 | 减少，或改用 shader 画 |
| 每帧都 `getImageData` | 绝对不要 |

**性能剖面的最快方法：**

```js
// 在 draw() 里加计时
const _t0 = performance.now();
draw(t);
if (t % 1 < 0.02) console.log("frame cost:", (performance.now() - _t0).toFixed(1) + "ms");
```

> 单帧超过 100ms 就说明有问题，正常应该在 10–30ms。

## C.7 颜色 / 亮度不对

| 现象 | 原因 | 修法 |
|---|---|---|
| 渲染出来比浏览器暗 | 色彩空间不一致 | 加 `--chroma-subsampling 444` 或用 `-pix_fmt yuv444p` |
| 渐变出现色带 | 8bit 量化 | 在 shader 里加 dithering 噪声 |
| 整体发灰 | 没做色彩管理 | 确认背景色不是纯黑，暗部带色相 |

**色带（banding）的通用解法：**

```glsl
// 加一点点噪声，把量化误差"打散"
col += (hash(gl_FragCoord.xy) - 0.5) * (1.0 / 255.0);
```

## C.8 HyperFrames 特有报错

| 报错 | 原因 | 修法 |
|---|---|---|
| 渲染卡住不动 | 页面在等外部资源（CDN） | **所有依赖本地化** |
| `ENOENT ffmpeg` | FFmpeg 不在 PATH | 装 FFmpeg |
| `data-composition-id` 找不到 | `#root` 上没写这个属性 | 补上 |
| 输出全黑 | `window.__timelines` 没注册 | 补 `window.__timelines["main"] = tl` |
| 时间轴不跟随 | timeline 不是 `paused: true` | 加 `paused: true` |

## C.9 环境类报错（Python / Chromium）

这两个是 Windows 上最高频的启动失败，**跟代码一点关系都没有**，全是环境问题。

| 报错 | 真实原因 | 修法 |
|---|---|---|
| `ModuleNotFoundError: No module named 'playwright'` | `pip install` 装进了 A 那个 Python，你跑的是 B 那个 | `which -a python` 找出带 OK 的那个，命令里写全路径 |
| `Executable doesn't exist at ...chromium_headless_shell-1234\...` | playwright 包版本和浏览器二进制版本不匹配 | `find_chromium()` 自动探测（已内置），或 `python -m playwright install chromium` |
| `ModuleNotFoundError: No module named 'PIL'` | 缺 Pillow | `$PY -m pip install pillow` |
| `ffmpeg: command not found` | FFmpeg 不在 PATH | `winget install Gyan.FFmpeg`，或手动加 bin 到 PATH |
| 渲染 8 分钟一帧不出 | 页面在等 CDN（`networkidle` 不触发） | **所有外部依赖本地化**，GSAP 下载到 `assets/vendor/` |

**一条命令定位到底是哪个 Python 的问题：**

```bash
for p in $(which -a python python3); do
  printf "%-70s " "$p"
  "$p" -c "import playwright, PIL; print('OK')" 2>/dev/null || echo "缺依赖"
done
```

输出：

```
C:\Users\xxx\.workbuddy\binaries\python\versions\3.13.12\python.exe      缺依赖
D:\Python\python.exe                                                     OK      ← 用这个
C:\Users\xxx\AppData\Local\Microsoft\WindowsApps\python.exe             缺依赖
```

**为什么会有三个？** 工具自带的运行时、你自己装的、Microsoft Store 的占位符，都会叫 `python`。PATH 顺序决定了默认命中的是哪个 —— 而它大概率不是装依赖的那个。

---

# 附录 D · 工程文件清单

这份手册对应的可运行工程，全部在你的机器上：

```
代码动漫/
├── AI代码动画_生产教学手册.md       ← 你正在读的这份
├── aca/                        ← 生产引擎（模板化，不再是单条 demo）
│   ├── index.html                   ← 唯一页面，画幅/模板/内容全由 URL 参数决定
│   ├── run.sh                       ← 单模板快速渲染（固化 Python 与 Chromium 路径）
│   ├── src/
│   │   ├── core/util.js             ← 工具：确定性随机、拆字、等字体
│   │   ├── core/stage.js            ← 画幅：16x9 / 9x16 / 3x4 / 1x1
│   │   ├── glsl.js                  ← WebGL shader 背景层（所有模板共享）
│   │   ├── particles.js             ← Canvas 2D 粒子层（所有模板共享）
│   │   └── main.js                  ← 加载器：按 ?t= 找模板，按 ?ep= 读内容
│   ├── templates/
│   │   ├── opening.js               ← 片头（视觉冲击）
│   │   ├── comparison.js            ← 左右对比（量级对撞）
│   │   ├── ranking.js               ← 数据排行榜（排名悬念）
│   │   └── steps.js                 ← 分步揭秘（逐层揭秘）
│   ├── episodes/
│   │   ├── ep01.json                ← 一期的 copy + data + script 路径
│   │   ├── ep02.json
│   │   └── ep03.json
│   ├── scripts/
│   │   ├── ep01_windvalley.txt      ← 口播稿（过 style_check）
│   │   ├── ep02_metal.txt
│   │   └── ep03_designer_vs_code.txt
│   ├── content/
│   │   ├── topics.json              ← ★ 30 期排期表
│   │   └── epXX.build.json          ← 打包产物，页面读这个（自动生成）
│   ├── engine/
│   │   ├── build.py                 ← ★ 一键生产：list / new / check / render / all
│   │   ├── style_check.py           ← ★ 口播稿文风自检 12 项
│   │   ├── render_frames.py         ← 逐帧渲染器（主力工具）
│   │   ├── layout_check.py          ← ★ 版式自检（不渲视频，2 秒出结果）
│   │   ├── layout_check_common.py   ← 版式自检的共用逻辑
│   │   ├── diag.py                  ← 运行时诊断（图层有没有初始化）
│   │   └── bench.py / bench2.py     ← 性能基准（定位瓶颈用）
│   ├── assets/vendor/gsap.min.js    ← 依赖本地化
│   └── out/                         ← 帧序列与试拍（中间产物，可清）
└── out/                             ← 最终成片
    ├── ep02_9x16.mp4                ← 竖屏成片（发抖音）
    ├── ep02_16x9.mp4                ← 横屏成片（发 B 站）
    └── ep02_9x16_cover.png          ← 封面（第 3 秒那一帧）
```

### D.0 每个文件解决什么问题（选装指南）

| 文件 | 什么时候用 | 不用会怎样 |
|---|---|---|
| `build.py` | **每一期** | 得手动改 JSON、手动敲渲染参数、手动校验，一期多花 40 分钟 |
| `style_check.py` | **写完口播稿** | 稿子节奏不对，渲完发出去完播率低，还不知道为什么 |
| `layout_check.py` | **每次改完 CSS** | 渲完整片才发现标题溢出，浪费 8 分钟 |
| `render_frames.py` | 需要传特殊参数时 | — |
| `run.sh` | 只想快速渲一个模板看效果 | 得手敲 8 个参数 |
| `diag.py` | 画面黑屏 / 元素不出现 | 只能盲猜是不是 GSAP 没加载 |
| `bench.py` / `bench2.py` | 渲染慢得离谱 | 不知道瓶颈在绘图还是在截图 |

**`build.py` 是这套系统的入口。** 四条命令覆盖一期视频的全生命周期：

```bash
/d/Python/python engine/build.py list                        # 看排期
/d/Python/python engine/build.py new ep04                    # 建骨架
/d/Python/python engine/build.py check ep04                  # 两道自检
/d/Python/python engine/build.py render ep04 --ratio 9x16    # 出片
```

**`layout_check.py` 解决的是「改一行 CSS 要渲 8 分钟才知道对不对」的问题**——用 DOM 量尺寸，2 秒出结果：

```bash
/d/Python/python engine/layout_check.py 16x9   # 横屏
/d/Python/python engine/layout_check.py 9x16   # 竖屏
```

输出里每个元素都有实际的 `x / y / 宽 / 高 / 字号`，并且标出溢出：

```
元素                        x       y       宽      高     字号  溢出
.headline                55     693     970    310  146.16px
.kicker                 111     607     858     33   28.08px
.subline                130    1111     820    194   34.02px
标题分行（每行必须 ≤ 1015px 才算安全）
  行0 AI CODE        宽   576.5px  占  53.4%   OK
  行1 ANIMATION      宽   861.8px  占  79.8%   OK
[ok] 版式无溢出
```

## D.1 一次渲染的完整调用链（理解这个就理解了整个体系）

```
URL  ?r=9x16&t=steps&ep=content/ep02.build.json
      │        │       │
      │        │       └─ main.js  fetch 内容 JSON
      │        └───────── main.js  查 NF.templates 找模板
      └────────────────── stage.js 写入 --stage-w / --stage-h / --type-scale

main.js
  ├── GLLayer.init(canvas)             图层0 shader 背景
  ├── ParticleLayer.init(canvas)       图层1 粒子
  ├── await NF.util.waitFonts()        等字体，否则首帧是默认字体
  └── def.build(ctx)                   交给模板自己造 DOM
        └── 返回 { timeline, layers: { bg(t), fx(t) } }
              │
              ├── window.__timelines["main"] = timeline
              └── window.__renderAt(t) = seek(t) + 渲染两层 + 模板自定义绘制

render_frames.py
  └── 对第 f 帧：t = f/60 → __renderAt(t) → 等两帧合成 → CDP 截图 → PNG
        └── 720 帧齐了 → ffmpeg -framerate 60 -i f_%05d.png → MP4
```

**一句话总结：`render_frames.py` 是「手」，`templates/xxx.js` 是「脑」，`window.__renderAt` 是两者之间的「神经」。**

**为什么必须是这条链而不是录屏：** 录屏受机器性能影响，机器卡一下，那 1/60 秒就丢了，成片就抖。逐帧渲染是「先定位、再拍照」，慢机器只是拍得慢，一帧都不会少。

## D.2 出一条新片（三步，不用碰代码）

```bash
# 1. 从排期生成骨架
/d/Python/python engine/build.py new ep05

# 2. 填 episodes/ep05.json 的 copy 字段 + 写 scripts/ep05.txt
#    copy 格式抄 templates/steps.js 里的 demo

# 3. 自检通过才出片
/d/Python/python engine/build.py all ep05 --ratio 9x16 16x9
```

`ep05` 的模板由 `content/topics.json` 决定，不用自己选。要换模板就改 `episodes/ep05.json` 的 `template` 字段：

```json
{ "template": "steps" }
```

---

# 结语 · 给你的三句话

**第一句：先做完，再做好。**

你现在已经有一条能跑的完整流水线了。别急着优化它的每一行代码，先用它做出 10 条片子发出去。数据会告诉你哪里该改。

**第二句：你的内容不在代码里，在"对比"里。**

观众不会因为你会写 GLSL 而关注你。他们关注你，是因为你说"设计师做这个要 3 天，我用了 40 行代码"。**永远把技术翻译成"省了多少事"。**

**第三句：产能就是护城河。**

这个赛道会越来越挤，AI 会让写代码越来越简单。但"一小时出 100 条片子"的系统能力，加上"知道什么好看"的审美判断，这两样 AI 替代不了。**把时间投在这两件事上。**
