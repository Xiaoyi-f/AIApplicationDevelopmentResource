# md-editor-v3 从零上手：小白 10 分钟做出 CSDN 同款 Markdown 编辑器

## 0. 先搞清楚：它到底解决什么问题

你平时写文章有两种状态：

- **写的时候**：一堆 `#`、`**`、`|` 符号，眼睛疼
- **看效果的时候**：想确认标题大不大、表格歪没歪、代码高亮对不对

传统做法是写完点一下"预览"，来回切换，很烦。

md-editor-v3 干的事就一件：**把"写"和"看"放在同一个屏幕上，你敲一个字，右边立刻变。**

```
┌─────────────────────────┬─────────────────────────┐
│  你在这里敲 # 标题       │  这里立刻出现大号标题    │
│  你在这里敲 ```java      │  这里立刻变代码块+高亮   │
└─────────────────────────┴─────────────────────────┘
        左：源码区（CodeMirror）      右：预览区（markdown-it 渲染）
```

就这么简单。CSDN、掘金、博客园那一类写作页面，本质都是这个东西。

---

## 1. 为什么选它，不选别的

你现在搜"Markdown 编辑器"，会跳出来一堆名字：Editor.md、Vditor、bytemd、Cherry、Toast UI……

对小白来说只有一个判断标准：**你用什么框架。**

| 你的项目 | 直接选它 | 为什么 |
| --- | --- | --- |
| Vue 3 | **md-editor-v3** | 就是为 Vue3 写的，`<MdEditor />` 一行搞定 |
| React | bytemd | 掘金在用的那套 |
| 纯 HTML 老项目 | Editor.md | 十年前的东西，除非维护老系统否则别碰 |
| 想要"像 Word 一样直接所见即所得" | Vditor | 三种模式切换，但配置更绕 |

**CSDN 自己现在用的就是 md-editor-v3**（做了皮肤定制）。所以你想要"和 CSDN 长得一样"，选它等于抄了标准答案，不用自己拼。

它底层是两件事：

- **CodeMirror 5**：负责左边那个能高亮、能折叠、能 Ctrl+F 的输入区
- **markdown-it**：负责把左边那堆符号翻译成右边的 HTML

你不需要懂这两个东西，知道有这么两层就行。

---

## 2. 动手前的准备（3 项检查）

| 检查项 | 要求 | 怎么查 |
| --- | --- | --- |
| Node.js | 18 以上 | 终端敲 `node -v`，出现 `v18.x` / `v20.x` / `v22.x` 都行 |
| npm | 跟着 Node 一起来的 | `npm -v` |
| 代码编辑器 | VS Code 就行 | —— |

Node 没装的话去 `https://nodejs.org` 下 LTS 版本，一路下一步，装完**重开终端**再 `node -v`。

---

## 3. 第一部分：让它先跑起来（4 步，每步一条命令）

### 3.1 建一个空项目

打开终端，进你想放项目的目录，敲：

```bash
npm create vite@latest md-demo -- --template vue-ts
```

这条命令会给你生成一个 Vue3 + TypeScript 的空壳项目，文件夹叫 `md-demo`。

> 注意 `--` 前面那个空格不能少，它是告诉 npm"后面这些参数是给 vite 的，不是给你的"。

然后进去，装依赖：

```bash
cd md-demo
npm install
```

看到 `added xxx packages` 就成功了。

### 3.2 装 md-editor-v3

```bash
npm install md-editor-v3
```

**只要这一条，不要装 codemirror、不要装 markdown-it、不要装 @codemirror/xxx。**
它已经把该带的都带在身上了，你多装反而会版本打架。这是新手最爱犯的错。

### 3.3 写最小可跑版本

打开 `src/App.vue`，把里面的内容**全部删掉**，换成这 12 行：

```vue
<template>
  <MdEditor v-model="text" style="height: 100vh" />
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { MdEditor } from 'md-editor-v3';
import 'md-editor-v3/lib/style.css';

const text = ref('# 你好，md-editor-v3\n\n左边写，右边看。');
</script>
```

逐行解释，一共就 4 个知识点：

| 这行在干嘛 | 说明 |
| --- | --- |
| `import { MdEditor }` | 把编辑器组件拿进来 |
| `import 'md-editor-v3/lib/style.css'` | **样式文件，漏了这行你就得到一个裸奔的巨大文本框** |
| `v-model="text"` | 双向绑定。你打字 → `text` 变量跟着变；你改 `text` → 编辑器里跟着变 |
| `style="height: 100vh"` | 高度。**不给高度它可能只剩一条缝**，这是第二大常见翻车点 |

### 3.4 启动

```bash
npm run dev
```

终端会打印一个地址，通常长这样：

```
  ➜  Local:   http://localhost:5173/
```

浏览器打开它。你应该看到：上半部分是工具栏（一排图标），下半部分是左边输入右边预览。

到这一步，核心功能已经有了。接下来是把它整成 CSDN 那样。

---

## 4. 第二部分：整成 CSDN 的观感

### 4.1 工具栏改成两行、按 CSDN 的顺序排

默认工具栏是一长串图标，挤在一行。CSDN 是分组的。

在 `<script setup>` 里加一个数组，然后在组件上绑定它：

```vue
<template>
  <MdEditor
    v-model="text"
    :toolbars="toolbars"
    style="height: 100vh"
  />
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { MdEditor } from 'md-editor-v3';
import type { ToolbarNames } from 'md-editor-v3';
import 'md-editor-v3/lib/style.css';

const text = ref('# 标题\n\n正文');

const toolbars: ToolbarNames[] = [
  // 第一排：文字样式
  'bold', 'underline', 'italic', 'strikeThrough', 'title', 'sub', 'sup',
  // 第二排：结构块
  'quote', 'unorderedList', 'orderedList', 'task', 'code', 'codeRow',
  'link', 'image', 'table', 'katex', 'mermaid',
  '-',                                          // 分隔符，就是一条竖线
  'revoke', 'next', '=',                        // 撤销、重做、换行
  'pageFullscreen', 'fullscreen', 'preview', 'catalog'
];
</script>
```

三个特殊符号，必须记住：

| 符号 | 意思 |
| --- | --- |
| `'-'` | **竖线分隔符**，把一个按钮组切开 |
| `'='` | **强制换行**，后面的按钮从新一排开始 |
| `'<custom>'` | 占位符，配合插槽放你自己写的按钮 |

认识几个常用的按钮名：

| 名字 | 界面上是 |
| --- | --- |
| `bold` / `italic` | 加粗 / 斜体 |
| `title` | 标题下拉（H1-H6） |
| `code` / `codeRow` | 代码块 / 行内代码 |
| `link` / `image` | 链接 / 图片 |
| `table` | 表格 |
| `katex` / `mermaid` | 公式 / 流程图 |
| `preview` / `catalog` | 预览开关 / 目录 |
| `save` | 保存按钮（要自己监听 `@onSave`） |

### 4.2 换主题

两个主题要分开设，别混：

```vue
<MdEditor
  v-model="text"
  previewTheme="github"
  codeTheme="atom"
  style="height: 100vh"
/>
```

| 属性 | 管什么 | 可选值（挑常用的） |
| --- | --- | --- |
| `previewTheme` | **右边预览区的排版风格** | `default`、`github`、`vuepress`、`mk-cute`、`smart-blue` |
| `codeTheme` | **代码块的高亮配色** | `atom`、`github`、`one-dark`、`vs`、`a11y` |

`github` + `atom` 是最接近 CSDN 观感的组合。

### 4.3 加中文界面、字数统计、行号

```vue
<MdEditor
  v-model="text"
  :toolbars="toolbars"
  :footers="footers"
  language="zh-CN"
  previewTheme="github"
  codeTheme="atom"
  :showCodeRowNumber="true"
  style="height: 100vh"
/>
```

```ts
import type { Footers } from 'md-editor-v3';

const footers: Footers[] = ['markdownTotal', '=', 'scrollSwitch'];
```

| 配置 | 效果 |
| --- | --- |
| `language="zh-CN"` | 工具栏气泡、目录、字数提示全变中文 |
| `footers` | 底部状态栏：总字数、同步滚动开关 |
| `showCodeRowNumber` | 代码块左边显示行号 |

到这里，颜值部分就完成 90% 了。

---

## 5. 第三部分：图片上传（90% 的人都卡在这）

### 5.1 为什么你自己写的上传不管用

工具栏那个图片按钮，点开能选文件、能拖拽，但它**不知道往哪传**。

你不给它一个函数，它就只能把你选的图变成 `blob:` 临时地址——刷新一下全裂。

所以要给它 `onUploadImg`。这里有个坑必须提前说：

> **它是个回调式接口。你必须、一定、绝对要调 `callback(urls)`。**
> 不调，编辑器就一直转圈，图片永远不出现。这是新手 90% 的失败原因。

### 5.2 前端完整代码

```ts
/**
 * files:  用户选的所有图片文件
 * callback: 你把上传后的 URL 数组传回去，编辑器才会插入图片
 */
const onUploadImg = async (
  files: File[],
  callback: (urls: string[] | { url: string; alt: string; title: string }[]) => void
) => {
  const urls = await Promise.all(
    files.map(
      (file) =>
        new Promise<string>((resolve, reject) => {
          const form = new FormData();
          form.append('file', file);

          fetch('http://localhost:8080/api/upload', {
            method: 'POST',
            body: form,
            headers: { Authorization: `Bearer ${localStorage.getItem('token') ?? ''}` }
          })
            .then((r) => r.json())
            .then((d: { data?: { url?: string } }) => resolve(d.data?.url ?? ''))
            .catch(reject);
        })
    )
  );

  callback(urls); // ← 漏了这一行，图片就永远不出现
};
```

绑上去：

```vue
<MdEditor v-model="text" :onUploadImg="onUploadImg" style="height: 100vh" />
```

### 5.3 后端完整代码（SpringBoot 3）

没有后端就用不了。下面这段可以直接放到你的 SpringBoot 项目里。

**`UploadController.java`**

```java
package com.demo.controller;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class UploadController {

    @Value("${file.upload-dir}")
    private String uploadDir;

    @PostMapping("/upload")
    public Map<String, Object> upload(@RequestParam("file") MultipartFile file) throws IOException {
        Map<String, Object> result = new HashMap<>();

        if (file == null || file.isEmpty()) {
            result.put("code", 400);
            result.put("msg", "文件为空");
            return result;
        }

        String original = file.getOriginalFilename() == null ? "unknown" : file.getOriginalFilename();
        String ext = original.contains(".")
                ? original.substring(original.lastIndexOf('.'))
                : ".png";

        String fileName = UUID.randomUUID().toString().replace("-", "") + ext;

        File dir = new File(uploadDir);
        if (!dir.exists() && !dir.mkdirs()) {
            result.put("code", 500);
            result.put("msg", "无法创建上传目录");
            return result;
        }

        file.transferTo(new File(dir, fileName));

        Map<String, Object> data = new HashMap<>();
        data.put("url", "http://localhost:8080/files/" + fileName);

        result.put("code", 200);
        result.put("msg", "ok");
        result.put("data", data);
        return result;
    }
}
```

**`WebConfig.java`**（把上传目录映射成可访问的 URL）

```java
package com.demo.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.config.annotation.ResourceHandlerRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

@Configuration
public class WebConfig implements WebMvcConfigurer {

    @Value("${file.upload-dir}")
    private String uploadDir;

    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        registry.addResourceHandler("/files/**")
                .addResourceLocations("file:" + uploadDir + "/");
    }
}
```

**`application.yml`**

```yaml
server:
  port: 8080

spring:
  servlet:
    multipart:
      max-file-size: 20MB
      max-request-size: 20MB

file:
  upload-dir: ./uploads
```

**`pom.xml`** 里必须有这个依赖，否则 `MultipartFile` 找不到：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

### 5.4 跨域必须处理

前端 `localhost:5173`，后端 `localhost:8080`，端口不同就是跨域。

上面 `@CrossOrigin(origins = "*")` 已经解决了。如果项目里有全局拦截器，要确认它没把 `OPTIONS` 请求拦掉，否则会出现：

```
Access to fetch at 'http://localhost:8080/api/upload' from origin
'http://localhost:5173' has been blocked by CORS policy
```

看到这句就是跨域没配对，不是编辑器的问题。

---

## 6. 第四部分：内容怎么拿出来用

### 6.1 内容就在 `text` 里

因为用了 `v-model="text"`，所以 `text.value` **就是完整的 Markdown 源码**。

存草稿：

```ts
const save = () => {
  localStorage.setItem('draft', text.value);
  console.log('已存本地，' + text.value.length + ' 字');
};

// 页面加载时恢复
const draft = localStorage.getItem('draft');
if (draft) text.value = draft;
```

发布到后端：

```ts
const publish = async () => {
  const title = text.value.split('\n')[0].replace(/^#+\s*/, '') || '未命名';
  const res = await fetch('http://localhost:8080/api/article', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem('token') ?? ''}`
    },
    body: JSON.stringify({ title, content: text.value })
  });
  console.log(await res.json());
};
```

工具栏那个 `save` 按钮要生效，得监听事件：

```vue
<MdEditor v-model="text" :toolbars="toolbars" @onSave="save" style="height: 100vh" />
```

### 6.2 想拿渲染后的 HTML？

用 `@onHtmlChanged`：

```vue
<MdEditor v-model="text" @onHtmlChanged="(html: string) => htmlOut = html" />
```

注意：**这个 HTML 是给"看"的，直接塞进别人页面会被 XSS 打。** 后端存库前、前端展示前都要过一遍消毒（Java 用 `owasp-java-html-sanitizer`，前端用 `DOMPurify`）。别拿用户输入直接 `v-html`。

---

## 7. 配置速查表（贴墙上）

| 属性 | 类型 | 常用值 | 作用 |
| --- | --- | --- | --- |
| `v-model` | string | —— | Markdown 内容 |
| `toolbars` | 数组 | 见 4.1 | 工具栏按钮 |
| `footers` | 数组 | `['markdownTotal','=','scrollSwitch']` | 底部状态栏 |
| `previewTheme` | string | `github` | 预览排版 |
| `codeTheme` | string | `atom` | 代码配色 |
| `language` | string | `zh-CN` | 界面语言 |
| `preview` | boolean | `true/false` | 是否显示右侧预览 |
| `showCodeRowNumber` | boolean | `true` | 代码行号 |
| `onUploadImg` | 函数 | 见 5.2 | 图片上传 |
| `placeholder` | string | `'开始写点什么…'` | 空状态提示 |
| `theme` | string | `'light'` / `'dark'` | 整体明暗 |
| `editorId` | string | `'my-editor'` | 配合目录锚点用 |
| `catalogLayout` | string | `'follow'` / `'right'` | 目录位置 |

事件（用 `@onXxx` 绑）：

| 事件 | 触发时机 |
| --- | --- |
| `onSave` | 点工具栏保存按钮 / `Ctrl+S` |
| `onChange` | 内容变化 |
| `onUploadImg` | 选图片 |
| `onHtmlChanged` | 渲染完 HTML |
| `onGetCatalog` | 目录生成完 |

---

## 8. 报错对照表（出问题先查这里）

| 现象 | 原因 | 修法 |
| --- | --- | --- |
| 编辑器是一大片没样式的文字，工具栏是乱码方块 | 漏了 `import 'md-editor-v3/lib/style.css'` | 补上这一行 |
| 编辑器只显示一条缝 / 高度塌了 | 没给高度 | 加 `style="height: 100vh"`，别用 `height="100%"` 除非父元素有高度 |
| 图片一直转圈，永远不出图 | `onUploadImg` 里没调 `callback(urls)` | 补上回调 |
| 图片出图了但刷新就裂 | 返回的是 `blob:` 地址 | 后端要返回真实 http URL |
| 控制台 `has been blocked by CORS policy` | 前后端端口不同 | 后端加 `@CrossOrigin` 或全局跨域配置 |
| `MdEditor is not a component` / 白屏 | 版本太老或安装不完整 | `npm install md-editor-v3@latest`，删 `node_modules` 重装 |
| 报 `Could not resolve "@codemirror/xxx"` | 自己额外装了 codemirror 6 包 | 卸掉，md-editor-v3 用的是 CM5，别混装 |
| 中文输入法打一半就跳字 | 极老版本 bug | 升到最新版 |
| 预览里的 HTML 表格/图标不显示 | 默认过滤裸 HTML | 需要放行就开 `htmlPreview`，但记住要消毒 |
| `Cannot read properties of null (reading 'value')` | 在 `onMounted` 前去碰了编辑器实例 | 用 `ref` 拿组件，在 `onMounted` 里操作 |

---

## 9. 完整可跑源码（一次性复制）

`src/App.vue` 全文替换成这个，就是一个能用的 CSDN 同款：

```vue
<template>
  <div class="layout">
    <header class="topbar">
      <span class="tab active">Markdown 编辑器</span>
      <span class="tab">富文本编辑器</span>
      <span class="grow"></span>
      <button class="btn" @click="save">保存草稿</button>
      <button class="btn primary" @click="publish">发布文章</button>
    </header>

    <MdEditor
      v-model="text"
      class="editor"
      language="zh-CN"
      previewTheme="github"
      codeTheme="atom"
      :toolbars="toolbars"
      :footers="footers"
      :showCodeRowNumber="true"
      :onUploadImg="onUploadImg"
      placeholder="开始写你的第一篇文章…"
      editorId="main-editor"
      @onSave="save"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { MdEditor } from 'md-editor-v3';
import type { ToolbarNames, Footers } from 'md-editor-v3';
import 'md-editor-v3/lib/style.css';

const text = ref<string>(
  '# 我的第一篇文章\n\n' +
  '左边写 Markdown，右边实时预览。\n\n' +
  '## 二级标题\n\n' +
  '- 支持列表\n' +
  '- 支持 **加粗**、*斜体*、`行内代码`\n\n' +
  '```java\n' +
  'public class Demo {\n' +
  '    public static void main(String[] args) {\n' +
  '        System.out.println("hello");\n' +
  '    }\n' +
  '}\n' +
  '```\n\n' +
  '| 列一 | 列二 |\n' +
  '| --- | --- |\n' +
  '| A | B |\n'
);

const toolbars: ToolbarNames[] = [
  'bold', 'underline', 'italic', 'strikeThrough', 'title', 'sub', 'sup',
  'quote', 'unorderedList', 'orderedList', 'task', 'code', 'codeRow',
  'link', 'image', 'table', 'katex', 'mermaid',
  '-',
  'revoke', 'next', '=',
  'pageFullscreen', 'fullscreen', 'preview', 'catalog'
];

const footers: Footers[] = ['markdownTotal', '=', 'scrollSwitch'];

const onUploadImg = async (
  files: File[],
  callback: (urls: string[] | { url: string; alt: string; title: string }[]) => void
) => {
  const urls = await Promise.all(
    files.map(
      (file) =>
        new Promise<string>((resolve, reject) => {
          const form = new FormData();
          form.append('file', file);
          fetch('http://localhost:8080/api/upload', {
            method: 'POST',
            body: form,
            headers: { Authorization: `Bearer ${localStorage.getItem('token') ?? ''}` }
          })
            .then((r) => r.json())
            .then((d: { data?: { url?: string } }) => resolve(d.data?.url ?? ''))
            .catch(reject);
        })
    )
  );
  callback(urls);
};

const save = () => {
  localStorage.setItem('draft', text.value);
  console.log('草稿已保存，', text.value.length, '字');
};

const publish = async () => {
  const title = text.value.split('\n')[0].replace(/^#+\s*/, '') || '未命名';
  try {
    const res = await fetch('http://localhost:8080/api/article', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('token') ?? ''}`
      },
      body: JSON.stringify({ title, content: text.value })
    });
    console.log(await res.json());
  } catch (e) {
    console.error('发布失败，检查后端是否启动', e);
  }
};

onMounted(() => {
  const draft = localStorage.getItem('draft');
  if (draft) {
    text.value = draft;
    console.log('已恢复本地草稿');
  }
});
</script>

<style scoped>
.layout {
  display: flex;
  flex-direction: column;
  height: 100vh;
  font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
}
.topbar {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 8px 16px;
  border-bottom: 1px solid #e6e6e6;
  background: #fff;
}
.tab {
  font-size: 14px;
  color: #888;
  padding: 6px 2px;
  cursor: pointer;
}
.tab.active {
  color: #fc5531;
  border-bottom: 2px solid #fc5531;
}
.grow {
  flex: 1;
}
.btn {
  padding: 6px 14px;
  border: 1px solid #ddd;
  background: #fff;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
}
.btn.primary {
  background: #fc5531;
  border-color: #fc5531;
  color: #fff;
}
.editor {
  flex: 1;
  height: 0 !important;
  min-height: 0;
}
</style>
```

配套 `src/main.ts`：

```ts
import { createApp } from 'vue';
import App from './App.vue';

createApp(App).mount('#app');
```

全局样式 `src/style.css` 里把默认边距清掉（Vite 模板自带一份，直接清空重写）：

```css
* {
  box-sizing: border-box;
}
html,
body,
#app {
  height: 100%;
  margin: 0;
  padding: 0;
}
```

---

## 10. 最后：验收清单

跑起来后逐条打勾，全中说明你成了：

- [ ] 打开页面看到工具栏两排图标
- [ ] 左边敲 `# 测试`，右边立刻变成大标题
- [ ] 工具栏按钮上悬停有中文提示
- [ ] 点"目录"按钮，能跳转到各个标题
- [ ] 点图片按钮选一张图，编辑器里出现 `![](http://localhost:8080/files/xxx.png)`
- [ ] 刷新页面，图片还在（说明不是 blob 地址）
- [ ] 底部显示总字数
- [ ] 点"保存草稿"再刷新，内容还在
- [ ] F12 看 `text` 变量，里面是纯 Markdown 源码

九条全过，你已经能拿它做个博客后台了。

---

## 附：三句话总结

1. **装一个包**：`npm install md-editor-v3` —— 别装别的。
2. **两行 import**：组件 + `style.css` —— 漏了样式就裸奔。
3. **给高度**：`style="height: 100vh"` —— 不给就塌。

剩下的都是锦上添花。
