# Vditor + Spring Boot：两种形态一次跑通（小白版）

> 一篇够用的教程。不讲选型、不讲原理，只做两件事：**能写**、**能看**。
> 后端存 Markdown 原文，前端两个组件，一个负责编辑，一个负责展示。
> 全文代码可直接复制运行。

---

## 0. 先把目标说清楚

```
用户写文章 ──► VditorEditor（ir 模式，Typora 同款）
                    │
                    │ 只上传 Markdown 原文这一段字符串
                    ▼
             Spring Boot 存进数据库
                    │
                    │ 读出来还是那段 Markdown
                    ▼
用户看文章 ──► VditorViewer（纯渲染，没有编辑框）
```

**核心只有一句话：数据库里存的是 Markdown 原文，一切渲染都在前端做。**

这样做的好处是内容永远可以再编辑，换主题、换样式、换渲染引擎都不用动数据库。

---

## 1. 为什么用 Vditor，一句话版

| 能力 | 说明 |
|---|---|
| 编辑 | `mode: 'ir'`，光标所在那一行显示源码，**其他行全是渲染好的样子**。这就是 Typora 的效果 |
| 渲染 | `Vditor.md2html()`，把 Markdown 转成 HTML 字符串，**不需要再引 markdown-it** |
| 一致性 | 编辑和渲染用的是同一个引擎（Lute，Rust 编译的 WASM），不会出现"编辑器里好好的、发出去排版错乱" |

对比一下：md-editor-v3、cherry-markdown 都是左右分栏（左边全程源码），做不出这种效果。

---

## 2. 后端：Spring Boot 只做三件事

### 2.1 依赖

`pom.xml` 里**不需要加任何跟 Markdown 有关的依赖**。只要有 `spring-boot-starter-web` 和你的 MyBatis-Plus 就够。

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

### 2.2 建表

```sql
CREATE TABLE IF NOT EXISTS `note` (
  `id`          BIGINT       NOT NULL AUTO_INCREMENT COMMENT '主键',
  `title`       VARCHAR(200) NOT NULL DEFAULT ''     COMMENT '标题',
  `content`     LONGTEXT                             COMMENT 'Markdown 原文',
  `create_time` DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `update_time` DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章表';
```

`content` 用 `LONGTEXT`，别用 `TEXT`。`TEXT` 上限 64KB，一篇长文加代码块很容易超。

### 2.3 实体

```java
package cn.xiaoyi.note.domain;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@TableName("note")
public class Note {

    @TableId(type = IdType.AUTO)
    private Long id;

    private String title;

    /** Markdown 原文。前端编辑、展示都靠这一个字段 */
    private String content;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;
}
```

### 2.4 文章接口

```java
package cn.xiaoyi.note.controller;

import cn.xiaoyi.note.domain.Note;
import cn.xiaoyi.note.mapper.NoteMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/notes")
@RequiredArgsConstructor
public class NoteController {

    private final NoteMapper noteMapper;

    /** 列表 */
    @GetMapping
    public List<Note> list() {
        return noteMapper.selectList(null);
    }

    /** 读一篇：返回的 content 就是 Markdown 原文 */
    @GetMapping("/{id}")
    public Note get(@PathVariable Long id) {
        return noteMapper.selectById(id);
    }

    /** 新建或更新 */
    @PostMapping
    public Note save(@RequestBody Note note) {
        if (note.getId() == null) {
            noteMapper.insert(note);
        } else {
            noteMapper.updateById(note);
        }
        return noteMapper.selectById(note.getId());
    }
}
```

`NoteMapper` 就是普通接口：

```java
package cn.xiaoyi.note.mapper;

import cn.xiaoyi.note.domain.Note;
import com.baomidou.mybatisplus.core.mapper.BaseMapper;

public interface NoteMapper extends BaseMapper<Note> {
}
```

### 2.5 图片上传（★ 这段最容易卡住）

Vditor 粘贴图片时会调你配置的上传地址，**它要求返回一个特定格式的 JSON**。格式不对，图片就插不进去，而且控制台不会有明显报错。

必须长这样：

```json
{
  "msg": "",
  "code": 0,
  "data": {
    "errFiles": ["失败的文件名.png"],
    "succMap": {
      "原始文件名.png": "/api/files/7f3a9c.png"
    }
  }
}
```

- `code` 为 `0` 表示成功
- `errFiles` 放失败的文件名数组，全成功就给空数组
- `succMap` 是「原文件名 → 可访问的 URL」的映射，Vditor 会拿这个 URL 写进 Markdown

```java
package cn.xiaoyi.note.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.*;

@RestController
@RequestMapping("/api/upload")
public class UploadController {

    /** 文件落在「项目运行目录/uploads」，和日志目录同一个基准 */
    private static final Path UPLOAD_DIR = Paths.get(System.getProperty("user.dir"), "uploads");

    private static final Set<String> ALLOW_EXT =
            Set.of(".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg");

    @PostMapping
    public Map<String, Object> upload(@RequestParam("file") MultipartFile[] files) {

        Map<String, String> succMap = new LinkedHashMap<>();
        List<String> errFiles = new ArrayList<>();

        for (MultipartFile file : files) {
            String name = file.getOriginalFilename();

            if (file.isEmpty() || name == null || name.isBlank()) {
                errFiles.add(name);
                continue;
            }

            String ext = name.contains(".")
                    ? name.substring(name.lastIndexOf(".")).toLowerCase()
                    : "";

            // 只放行图片，防止传上来 .php/.jsp 之类
            if (!ALLOW_EXT.contains(ext)) {
                errFiles.add(name);
                continue;
            }

            String stored = UUID.randomUUID().toString().replace("-", "") + ext;

            try {
                Files.createDirectories(UPLOAD_DIR);
                file.transferTo(UPLOAD_DIR.resolve(stored).toFile());
                // 返回给前端的可访问地址
                succMap.put(name, "/api/files/" + stored);
            } catch (IOException e) {
                errFiles.add(name);
            }
        }

        Map<String, Object> data = new HashMap<>();
        data.put("errFiles", errFiles);
        data.put("succMap", succMap);

        Map<String, Object> result = new HashMap<>();
        result.put("msg", errFiles.isEmpty() ? "" : "部分文件上传失败");
        result.put("code", 0);          // 0 = 成功
        result.put("data", data);
        return result;
    }
}
```

### 2.6 让上传的图片能被访问 + 允许跨域

```java
package cn.xiaoyi.note.config;

import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.config.annotation.CorsRegistry;
import org.springframework.web.servlet.config.annotation.ResourceHandlerRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

import java.nio.file.Paths;

@Configuration
public class WebConfig implements WebMvcConfigurer {

    /** 把 /api/files/** 映射到磁盘 uploads 目录 */
    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        String dir = Paths.get(System.getProperty("user.dir"), "uploads")
                .toUri().toString();          // 自动处理 Windows 的盘符和斜杠
        registry.addResourceHandler("/api/files/**")
                .addResourceLocations(dir);
    }

    /** 前端 dev server 和后端不同端口时必需 */
    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/api/**")
                .allowedOriginPatterns("*")
                .allowedMethods("GET", "POST", "PUT", "DELETE", "OPTIONS")
                .allowCredentials(true)
                .maxAge(3600);
    }
}
```

### 2.7 上传大小限制（不改这行会报 `MaxUploadSizeExceededException`）

Spring Boot 默认单文件上限只有 **1MB**，手机拍的照片随便就超了。

```yaml
spring:
  servlet:
    multipart:
      max-file-size: 10MB
      max-request-size: 50MB
```

到这里后端就完事了。一共 4 个文件 + 1 行配置。

---

## 3. 前端：先解决一次性的准备工作

### 3.1 装依赖

```bash
npm i vditor
npm i dompurify
npm i -D @types/dompurify
```

### 3.2 把静态资源搬到自己项目里（★ 不做这步百分之百白屏）

Vditor 运行时要去 CDN 取一个叫 `lute.min.js` 的渲染引擎。默认地址是 unpkg，国内网络十有八九加载不出来，表现就是**编辑器区域一片空白，控制台没有任何报错**。

```bash
mkdir -p public/vditor
cp -r node_modules/vditor/dist/* public/vditor/
```

只做一次会忘，挂到 `package.json` 的 `postinstall`，以后每次 `npm i` 自动同步：

```json
{
  "scripts": {
    "postinstall": "node -e \"const fs=require('fs');fs.cpSync('node_modules/vditor/dist','public/vditor',{recursive:true,force:true})\""
  }
}
```

验证方法：浏览器打开 `http://localhost:5173/vditor/js/lute/lute.min.js`，能看到内容就对了。

### 3.3 跨域代理（前端 5173，后端 8080）

`vite.config.ts`：

```ts
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
      },
    },
  },
})
```

有了这个，前端里所有 `/api/...` 的请求都会转到后端，上传返回的 `/api/files/xxx.png` 也能直接显示，省掉一堆跨域和绝对路径的麻烦。

---

## 4. 一份共享配置

编辑和展示**必须用同一份配置**，否则两边排版会不一致。新建 `src/components/vditor/vditor.config.ts`：

```ts
import type { IOptions } from 'vditor'

export const vditorOptions: IOptions = {
  // ★ 必须指向自托管目录，否则白屏
  cdn: '/vditor',

  // ===== 编辑器相关 =====
  height: 560,
  theme: 'classic',
  icon: 'ant',
  cache: { enable: false },      // 关掉本地缓存，避免内容串稿
  undoDelay: 30,

  toolbar: [
    'emoji', 'headings', 'bold', 'italic', 'strike', 'link', '|',
    'list', 'ordered-list', 'check', 'outdent', 'indent', '|',
    'quote', 'line', 'code', 'inline-code', '|',
    'upload', 'table', '|',
    'undo', 'redo', '|',
    'fullscreen', 'preview',
  ],

  // 粘贴 / 拖拽图片时调用
  upload: {
    url: '/api/upload',
    fieldName: 'file',
    max: 10 * 1024 * 1024,
    accept: 'image/*',
  },

  // ===== 预览（展示端也读这一段）=====
  preview: {
    theme: { current: 'light' },
    hljs: {
      style: 'github',
      lineNumber: true,
    },
    math: {
      engine: 'KaTeX',
    },
    markdown: {
      // ★ 默认是 false，等于允许任意 HTML 直出。用户内容必须开
      sanitize: true,
      toc: true,
      mark: true,
    },
  },
}
```

`sanitize: true` 这一行没有商量余地。默认值为 `false`，意味着用户在文章里写 `<img src=x onerror=alert(1)>` 就会在你的展示页执行脚本。这是存储型 XSS，所有访客都会中招。

---

## 5. 形态一：写（ir 即时渲染）

`src/components/vditor/VditorEditor.vue`：

```vue
<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import Vditor from 'vditor'
import 'vditor/dist/index.css'
import { vditorOptions } from './vditor.config'

const props = defineProps<{ modelValue: string }>()
const emit = defineEmits<{ 'update:modelValue': [value: string] }>()

const box = ref<HTMLDivElement>()
let vd: Vditor | null = null

onMounted(() => {
  if (!box.value) return

  vd = new Vditor(box.value, {
    ...vditorOptions,

    // ★ 只有这一行决定"是不是 Typora 效果"
    mode: 'ir',

    value: props.modelValue || '',

    // 内容变化时回传给父组件
    input: (val: string) => emit('update:modelValue', val),
  })
})

// 父组件从接口拿到内容后回填
watch(
  () => props.modelValue,
  (val) => {
    if (!vd) return
    if (vd.getValue() === (val || '')) return   // 防止自己触发自己，形成死循环
    vd.setValue(val || '')
  }
)

// 必须销毁，否则切换路由后定时器和事件监听会残留
onBeforeUnmount(() => {
  vd?.destroy()
  vd = null
})
</script>

<template>
  <div ref="box" />
</template>
```

### `mode` 三个值，一句话说清

| 值 | 效果 | 什么时候用 |
|---|---|---|
| `'ir'` | 光标行显示源码，其他行渲染好 | **写文章**（就是你要的这个） |
| `'sv'` | 左右分栏，左源码右成品 | 表格、代码块特别多的时候更好编辑 |
| `'wysiwyg'` | 全程成品，看不到任何 Markdown 符号 | 给完全不懂 Markdown 的人用 |

想要编辑时能在三种模式间切换，加个下拉调 `vd.setMode('sv')` 就行。

---

## 6. 形态二：看（纯渲染，不要编辑框）

`src/components/vditor/VditorViewer.vue`：

```vue
<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import Vditor from 'vditor'
import 'vditor/dist/index.css'
import DOMPurify from 'dompurify'
import { vditorOptions } from './vditor.config'

const props = defineProps<{ content: string }>()

const html = ref('')

async function render(md: string) {
  if (!md) {
    html.value = ''
    return
  }

  // ★ 静态方法，不创建编辑器实例，只把 Markdown 转成 HTML 字符串
  const raw = await Vditor.md2html(md, vditorOptions)

  // sanitize: true 已经过滤了一遍，这里再补一层，成本几乎为零
  html.value = DOMPurify.sanitize(raw, {
    ADD_ATTR: ['target', 'data-lang', 'class'],
  })
}

onMounted(() => render(props.content))
watch(() => props.content, (val) => render(val))
</script>

<template>
  <!-- ★ vditor-reset 这个类不能省，所有排版样式都挂在它下面 -->
  <div class="vditor-reset vditor-reset--anchor" v-html="html" />
</template>
```

### 为什么不用 `Vditor.preview()`

两个都能用：

| API | 用法 | 区别 |
|---|---|---|
| `Vditor.md2html(md, opts)` | 返回 HTML 字符串 | 你可以自己塞进任意容器、自己加动画、自己缓存 |
| `Vditor.preview(el, md, opts)` | 直接把内容挂到指定 DOM | 省一步，但它会自己加 `vditor-reset` 类，多次调用会**叠加内容** |

推荐 `md2html`：拿到字符串之后你就是完全自由的，还能存进 localStorage 做缓存。

### 展示端的一个加分项

`Vditor` 渲染出来的图片、链接默认没有懒加载，长文里图片一多首屏很慢。想补，在 `render` 之后给图片加 `loading="lazy"`：

```ts
html.value = html.value.replace(/<img /g, '<img loading="lazy" ')
```

---

## 7. 页面里怎么用

```vue
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import VditorEditor from '@/components/vditor/VditorEditor.vue'
import VditorViewer from '@/components/vditor/VditorViewer.vue'

const draft = ref('')     // 编辑中的内容
const preview = ref('')   // 预览的内容

const loading = ref(false)

function show() {
  preview.value = draft.value
}

async function save() {
  loading.value = true
  try {
    const res = await fetch('/api/notes', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title: '我的第一篇', content: draft.value }),
    })
    console.log('saved', await res.json())
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  const res = await fetch('/api/notes/1')
  if (res.ok) {
    const note = await res.json()
    if (note?.content) draft.value = note.content
  }
})
</script>

<template>
  <div style="display: flex; gap: 24px;">
    <div style="flex: 1;">
      <h3>写</h3>
      <VditorEditor v-model="draft" />
      <button :disabled="loading" @click="save">保存</button>
      <button @click="show">预览</button>
    </div>

    <div style="flex: 1;">
      <h3>看</h3>
      <VditorViewer :content="preview" />
    </div>
  </div>
</template>
```

左边写、右边同步预览，两套组件互不干扰。真实项目里通常是两个页面（`/edit/:id` 和 `/article/:id`），或者同一页面用 tab 切换。

---

## 8. 五个坑，按踩到的概率排

### 坑 1：编辑器一片空白，控制台没有任何报错

**原因**：`cdn` 没指对，`lute.min.js` 加载失败。
**排查**：浏览器直接访问 `http://localhost:5173/vditor/js/lute/lute.min.js`。
**修**：确认 `public/vditor/` 目录里有 `js/lute/lute.min.js`，并且配置里 `cdn: '/vditor'`（注意不要写成 `/vditor/` 带斜杠，某些版本会拼成双斜杠）。

### 坑 2：展示页排版全乱，标题不大、列表没点

**原因**：忘了给容器加 `class="vditor-reset"`。`md2html` 只返回内容片段，不带样式容器。
**修**：`<div class="vditor-reset" v-html="html" />`。

### 坑 3：图片粘贴进去不显示，或上传后端 500

**原因**：返回 JSON 格式不对。Vditor 只认 `code` / `data.errFiles` / `data.succMap` 这个结构。
**排查**：F12 → Network → 点那个 `/api/upload` 请求 → 看 Response。
**修**：按 2.5 节那个 `Map` 结构返回。另外注意 `@RequestParam("file")` 要和前端 `upload.fieldName` 一致。

### 坑 4：上传 1MB 以上报错 `MaxUploadSizeExceededException`

**原因**：Spring Boot 默认 `max-file-size: 1MB`。
**修**：2.7 节那两行配置。

### 坑 5：切换文章后，旧内容还留在编辑器里 / 内容越盖越多

**原因**：`Vditor` 实例没销毁，或者反复 `preview` 到同一个容器。
**修**：

- 编辑器：`onBeforeUnmount` 里必须调 `vd.destroy()`
- 展示端如果用 `Vditor.preview`：每次调用前 `el.innerHTML = ''`

### 附加坑：`window is not defined`

**原因**：Nuxt / SSR 环境里 Vditor 在服务端执行了。
**修**：整个组件用 `<ClientOnly>` 包起来，或者动态导入 `Vditor`：

```ts
const Vditor = (await import('vditor')).default
```

---

## 9. 上线前自查清单

照着打勾，全绿就能发：

- [ ] `public/vditor/js/lute/lute.min.js` 存在，浏览器能直接访问
- [ ] `vditor.config.ts` 里 `cdn: '/vditor'`、`preview.markdown.sanitize: true`
- [ ] `application.yml` 里配了 `max-file-size: 10MB`
- [ ] 上传接口返回的是 `code` / `data.errFiles` / `data.succMap`
- [ ] 展示端容器有 `class="vditor-reset"`
- [ ] 编辑器组件卸载时调了 `destroy()`
- [ ] 在文章里故意写一段 `<script>alert(1)</script>`，展示页**没有**弹窗
- [ ] 手机拍一张 5MB 的图粘贴进编辑器，能显示
- [ ] 从数据库读一篇老文章进编辑器，编辑区内容正常、不是空白

---

## 10. 全流程串一遍

```
1. 建表 note（content 用 LONGTEXT）
2. 写 Note / NoteMapper / NoteController
3. 写 UploadController（返回 code + succMap）
4. WebConfig 配 /api/files/** 和 CORS
5. application.yml 调大上传上限
6. 前端 npm i vditor dompurify
7. 把 node_modules/vditor/dist 拷到 public/vditor
8. vite 配 /api 代理
9. vditor.config.ts 写共享配置
10. VditorEditor.vue（mode: 'ir'）+ VditorViewer.vue（md2html）
11. 页面里一个 v-model 接编辑器，一个 :content 接展示
```

十一步，全部代码在本文里。**不需要 markdown-it，也不需要任何 Markdown 相关的后端依赖。**

---

## 一页速查

| 我要 | 怎么写 |
|---|---|
| Typora 那种编辑效果 | `new Vditor(el, { mode: 'ir' })` |
| 左右分栏编辑 | `mode: 'sv'` |
| 纯渲染成 HTML | `await Vditor.md2html(md, opts)` |
| 纯渲染直接挂载 | `await Vditor.preview(el, md, opts)` |
| 编辑时切模式 | `vd.setMode('sv')` |
| 拿当前内容 | `vd.getValue()` |
| 设置内容 | `vd.setValue(md)` |
| 改完是否触发 input | `setValue` 会触发，注意防循环 |
| 销毁 | `vd.destroy()` |
| 静态资源 | `cdn: '/vditor'` 指向 `public/vditor` |
| 防 XSS | `preview.markdown.sanitize: true` |
| 显示样式 | 容器加 `class="vditor-reset"` |
