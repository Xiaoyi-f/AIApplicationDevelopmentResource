# Vue3 + Spring Boot 的 Markdown 功能 —— 小白也能看懂的超详细教学

> **这份是升级版**，相比初版做了三件事：
> ① 开头补了一章「先搞清楚你要哪一种编辑器」，把选型讲透，避免一开始就选错；
> ② 修掉了初版三处会埋雷的地方（`html: true` + `v-html` 的 XSS、cherry-markdown 的措辞、组件代码缺声明）；
> ③ **新增一整章**：用 Vditor 做出「**只有光标那一行是 Markdown 源码，其他行全是渲染好的样子**」的 Typora 效果。

---

## 0. 先看一张图：Markdown 编辑器的三种形态

同样是「编辑 Markdown」，业内有三种完全不同的产品形态。搞不清这个，后面的选型、组件写法、踩坑全都会错位。

```
形态一：左右分栏（cherry-markdown / md-editor-v3 / ByteMD）
┌──────────────────┬──────────────────┐
│ # 标题            │  标题             │
│ 这是**加粗**      │  这是加粗          │
│ 正在输入的这一行   │  （右边同步出现）  │
└──────────────────┴──────────────────┘
   左边：永远全是源码    右边：永远全是成品
   两套 DOM，两个区域，互不干扰


形态二：即时渲染 ir（Vditor 的 ir 模式）★ 本文第 7 章的主角
┌─────────────────────────────────────┐
│  标题                                │  ← 已经渲染（没有 # 了）
│  这是加粗                             │  ← 已经渲染（没有 ** 了）
│  # 正在输入的这一行                   │  ← 只有光标这一行露出源码
└─────────────────────────────────────┘
   一个区域，光标行之外全部是成品


形态三：纯所见即所得 wysiwyg（Typora / Milkdown / Vditor 的 wysiwyg）
┌─────────────────────────────────────┐
│  标题                                │
│  这是加粗                             │
│  正在输入的这一行                     │  ← 连源码都不出现，全程成品
└─────────────────────────────────────┘
```

**这三种没有优劣，只有适用场景。** 下面用一张表说清。

---

## 1. 选型：你到底要哪一种「Markdown 编辑」

### 1.1 三个形态的核心差别

| | 分栏（sv） | 即时渲染（ir） | 所见即所得（wysiwyg） |
|---|---|---|---|
| 源码可见 | 全程可见 | **只有光标行可见** | 不可见（或按需切换） |
| 屏幕占用 | 两栏，窄屏憋屈 | 一栏，舒服 | 一栏，最舒服 |
| 改语法 | 直接改，最自由 | 光标行可改 | 要切回源码模式 |
| 大表格编辑 | **最好用** | 容易跳格 | 一般 |
| 代码块编辑 | **最好用** | 缩进/换行偶有异常 | 一般 |
| 新手友好度 | 中（要懂左右对应关系） | **高**（所见即所得） | 最高 |
| 典型代表 | cherry-markdown、md-editor-v3 | **Vditor `mode: 'ir'`** | Milkdown、Typora |

### 1.2 常用的几个库，一句话定位

| 库 | 类型 | 支持的模式 | 体积量级 | 一句话说明 |
|---|---|---|---|---|
| **cherry-markdown** | Vue/原生组件 | 只有分栏 | 中 | 腾讯出品，功能全（表格、公式、流程图、脚注），双栏 |
| **md-editor-v3** | Vue3 组件 | 只有分栏 | 中大（内含 CodeMirror 6） | 开箱即用，主题好看，TypeScript 友好 |
| **Vditor** | 原生 JS（Vue 里包一层即可） | **sv / ir / wysiwyg 三种都有** | 大（含 Lute WASM） | 唯一一个三种形态都给你、且带完整工具栏的 |
| **Milkdown** | Vue3 / ProseMirror | 真 wysiwyg | 中大 | 最像 Notion，但要自己装 plugin 拼装 |
| **markdown-it** | **纯解析器，无界面** | — | 小（约 30KB gzip） | 只做「Markdown → HTML」，前台展示用它 |

### 1.3 一个关键认知：cherry-markdown 不是「所见即所得」

初版把它写成「所见即所得，左边打字右边实时预览」——这两句是矛盾的。

- **所见即所得**（WYSIWYG）= 你看到什么就是最终效果，**屏幕上不存在 Markdown 语法符号**
- **cherry-markdown 是双栏**：左边永远是 `# 标题` 这样的源码，右边是渲染结果

真正的「所见即所得」在 Markdown 世界里只有 Typora、Milkdown、Vditor 的 `wysiwyg` 模式。而「边写边渲染、只留光标行源码」这个中间形态，只有 **Vditor 的 `ir` 模式**。

> 这个区分不是文字游戏。写文档、做技术选型、面试被问到，一开口说错就是减分项。

### 1.4 本文的结论（也是我推荐的架构）

```
后台管理端（写课程、写笔记、写商品详情）→ Vditor mode: 'ir'
前台展示端（学员看、买家看）            → markdown-it
```

理由：

1. **写的人爽** —— `ir` 模式最接近普通人的直觉，不用盯两栏
2. **看的人快** —— 前台只引 markdown-it（约 30KB gzip），不加载编辑器那几百 KB
3. **两边解耦** —— 编辑器将来换成 cherry 或 md-editor-v3，只要接口一致，业务代码一行不用改（第 7.11 节给实现）

---

## 2. Markdown 是个啥？3 分钟看懂

### 2.1 一句话解释

Markdown 是一种「**用纯文字表达排版**」的写法。你打出来的还是纯文字，但加了几个特殊符号，程序就能把它变成漂亮的页面。

### 2.2 举个例子

你写（这是「Markdown 原文」，就存在数据库里）：

````markdown
# 反转链表

这道题用 **三指针** 法。

代码：
```java
ListNode prev = null, cur = head;
while (cur != null) { ... }
```
````

程序渲染后，用户看到的是：

- 「反转链表」变成**大标题**
- 「三指针」变成**加粗**
- 那段 java 代码变成**带颜色高亮的代码块**

### 2.3 你只需要记住这一句

> **存的是「纯文本」（带 `#`、`**`、```` ``` ```` 这些符号），看的时候才临时把它变成漂亮的 HTML 页面。**

后面所有的前端、后端逻辑，都围绕这句展开。

---

## 3. 整体架构：前端 Vue3 和后端 Spring Boot 各管什么

用一张「文字版架构图」说明（这是本文最重要的图）：

```
┌─────────────────────────────────────────────────────┐
│              前端  Vue3（frontend-vue/ 目录）          │
│                                                       │
│   ① 写笔记：MarkdownEditor.vue（Vditor / cherry 编辑器）│
│   ② 看笔记：MarkdownRender.vue（markdown-it 渲染器）    │
│   ③ 接线页面：QuestionView.vue / NoteCard.vue           │
│                                                       │
│   前端只干两件事：把文字「写进去」、把文字「显示出来」    │
└──────────────────────────┬────────────────────────────┘
                           │   HTTP 请求（JSON）
                           ▼
┌─────────────────────────────────────────────────────┐
│            后端  Spring Boot（backend/ 目录）           │
│                                                       │
│   ① 存笔记：NoteServiceImpl（原文字符串存 MySQL）        │
│   ② 折叠/摘要：MarkdownAST + MarkdownUtil（Flexmark 解析）│
│   ③ 下载笔记：NoteServiceImpl（把笔记拼成 .md）           │
│   ④ 批量导入题目：QuestionServiceImpl（解析 Markdown）    │
│   ⑤ 图片上传：UploadController → LocalFileServiceImpl    │
│                                                       │
│   后端干三件事：把文字「存起来」、对文字「做计算」、存图片  │
└─────────────────────────────────────────────────────┘
```

**记住这个分工口诀**：

- **前端 = 写 + 看**
- **后端 = 存 + 算 + 存图片**

---

## 4. 后端 Spring Boot：Markdown 相关的 5 件事

后端核心文件只有 5 个，围绕「存、算、存图片」展开：

| 文件 | 作用 |
|---|---|
| `MarkdownAST.java` | Markdown 的「翻译官」——把文字变成一棵「树」，方便后端做判断 |
| `MarkdownUtil.java` | 对翻译官的简单封装 |
| `NoteServiceImpl.java` | 笔记的增删改查 + 折叠 + 下载 |
| `QuestionServiceImpl.java` | 题目的批量导入（把 Markdown 变成题目） |
| `LocalFileServiceImpl.java` | 图片上传 |

### 4.1 先理解一个关键概念：AST（抽象语法树）

**为什么要「翻译」成树？**

后端要干这些事：「判断笔记长不长」「有没有图片」「截取前 250 字摘要」「按标题层级导入题目」。如果只是把 Markdown 当**一串普通字符串**，这些事很难做（比如「有没有图片」你要自己写正则去匹配 `![...](...)`，很麻烦还容易错）。

所以后端用了一个叫 **Flexmark** 的库，把 Markdown 文本解析成一棵「树」（专业名词叫 **AST，抽象语法树**）。

比如这段 Markdown：

````markdown
# 第一章
这是第一段。
## 第一节
- 列表项
````

解析成树之后，大概长这样：

```
Document（整个文档，是树的根）
├── Heading(级别=1)  → 「# 第一章」
├── Paragraph        → 「这是第一段。」
├── Heading(级别=2)  → 「## 第一节」
└── BulletList
    └── ListItem     → 「列表项」
```

**看懂了吗？** 一段文字被拆成了一个个「节点」，每个节点有类型（标题/段落/列表/图片）和内容。后端只要「遍历这棵树、看节点类型」，就能轻松做各种判断。

`MarkdownAST.java` 的构造函数就干这一件事：

```java
public class MarkdownAST {
    private final Document markdownAST;   // 解析后的树根

    public MarkdownAST(String markdownText) {
        // 创建 Flexmark 解析器
        Parser parser = Parser.builder().build();
        // 把 Markdown 文本解析成树
        this.markdownAST = parser.parse(markdownText);
    }
}
```

> 大白话：`new MarkdownAST(文字)` 之后，你就拿到了一棵可以随便逛的「文档树」。

### 4.2 事情一：判断「要不要折叠」+ 截取「摘要」

这是后端最常用的 Markdown 功能。场景：**笔记列表页**。如果一篇笔记特别长（或者有图片），列表页就会很长很卡，所以要把它「折叠」起来，只显示一小段摘要。

`MarkdownAST.java` 里的判断方法：

```java
// 判断要不要折叠
public boolean shouldCollapse(int maxChars) {
    return hasImages() || markdownText.length() > maxChars;
}
```

翻译成人话：满足**任意一条**就要折叠——

- 笔记里有图片（`hasImages()`）；或者
- 笔记文字超过 **250 个字符**（`maxChars`）。

`MarkdownUtil.java` 把这个阈值写死成 250：

```java
public static boolean needCollapsed(String markdown) {
    MarkdownAST ast = new MarkdownAST(markdown);
    return ast.shouldCollapse(250);   // 超过 250 字 或 有图 → 折叠
}

public static String extractIntroduction(String markdown) {
    MarkdownAST ast = new MarkdownAST(markdown);
    return ast.extractIntroduction(250);  // 截 250 字摘要
}
```

截摘要的方法（在 `MarkdownAST.java` 里）：

```java
public String extractIntroduction(int maxChars) {
    StringBuilder introText = new StringBuilder();
    // 遍历树的每个顶层节点
    for (Node node : markdownAST.getChildren()) {
        // 只收集「标题」和「段落」，跳过代码块、列表、图片
        if (node instanceof Heading || node instanceof Paragraph) {
            String renderedText = getNodeText(node);   // 取出纯文字
            int remaining = maxChars - introText.length();
            introText.append(renderedText, 0, Math.min(remaining, renderedText.length()));
            if (introText.length() >= maxChars) break;  // 凑够 250 字就停
        }
    }
    return introText.toString().trim() + "...";   // 末尾加省略号
}
```

**这段代码在业务里怎么用？** 在 `NoteServiceImpl.getNotes()`（获取笔记列表）：

```java
if (MarkdownUtil.needCollapsed(note.getContent())) {
    noteVO.setNeedCollapsed(true);                                   // 告诉前端：要折叠
    noteVO.setDisplayContent(MarkdownUtil.extractIntroduction(note.getContent())); // 给摘要
} else {
    noteVO.setNeedCollapsed(false);
}
```

返回给前端的数据里，多了两个字段（`NoteVO.java`）：

```java
private String content;                 // 完整 Markdown 原文
private Boolean needCollapsed = false;  // 要不要折叠
private String displayContent;          // 折叠时显示的摘要
```

> **设计亮点**：后端一次算好「要不要折叠」和「摘要」，前端只管照着显示，不用自己解析 Markdown。

### 4.3 事情二：存笔记（最简单，但最重要）

先说清楚一个认知：**后端存笔记，就是存一段「纯文本字符串」**，不做任何 Markdown 转换。

在 `NoteServiceImpl.createNote()`（创建笔记）：

```java
public ApiResponse<CreateNoteVO> createNote(CreateNoteRequest request) {
    Note note = new Note();
    BeanUtils.copyProperties(request, note);   // 把请求里的 content 拷进 Note 对象
    note.setAuthorId(userId);
    noteMapper.insert(note);                  // 存进 MySQL
    ...
}
```

`content` 就是那段 Markdown 原文，直接存进数据库的 `note` 表。**数据库里永远是 Markdown 原文，不是渲染好的 HTML。**

> 为什么存原文不存 HTML？因为原文是「源头数据」，以后想导出、想搜索、想换渲染库，都能随时重新处理；存成 HTML 就定死了。

### 4.4 事情三：下载笔记（把一堆笔记拼成一份 .md 文件）

场景：用户点「下载笔记」，想把自己所有笔记打包成一个 Markdown 文件带走。

`NoteServiceImpl.downloadNote()` 的核心思路——用 `StringBuilder` **手动拼出 Markdown 语法**：

```java
public ApiResponse<DownloadNoteVO> downloadNote() {
    Long userId = requestScopeData.getUserId();
    List<Note> userNotes = noteMapper.findByAuthorId(userId);   // 查出所有笔记

    // 拿到题目分类树（大分类 → 子分类）
    List<CategoryVO> categoryTree = categoryService.buildCategoryTree();

    StringBuilder markdownContent = new StringBuilder();       // 用来拼 Markdown

    for (CategoryVO categoryVO : categoryTree) {
        for (CategoryVO.ChildrenCategoryVO children : categoryVO.getChildren()) {
            for (Question question : 该分类下的题目) {
                markdownContent.append("# ").append(categoryVO.getName()).append("\n");   // 一级标题
                markdownContent.append("## ").append(children.getName()).append("\n");    // 二级标题
                markdownContent.append("### [").append(question.getTitle()).append("]")
                        .append("(https://notes.kamacoder.com/questions/")
                        .append(question.getQuestionId()).append(")\n");                  // 三级标题+链接
                markdownContent.append(note.getContent()).append("\n");                  // 笔记正文
            }
        }
    }

    DownloadNoteVO vo = new DownloadNoteVO();
    vo.setMarkdown(markdownContent.toString());   // 把拼好的整段 Markdown 返回
    return ApiResponseUtil.success("生成笔记成功", vo);
}
```

拼出来的 `.md` 长这样：

```markdown
# 数据结构
## 数组
### [两数之和](https://notes.kamacoder.com/questions/1)
两数之和的哈希表写法：……

## 链表
### [反转链表](https://notes.kamacoder.com/questions/2)
反转链表用三指针……
```

> **大白话**：这里后端在「**反向写 Markdown**」——不是解析，而是用代码手动拼出 `#`、`##`、`###` 这些标题符号。

### 4.5 事情四：批量导入题目（Markdown → 题目 + 分类）

这是后端最复杂的 Markdown 业务。管理员粘贴一份**格式规范的 Markdown**，后端把它解析成「大分类 + 子分类 + 题目」，一次性写进数据库。

约定格式（`#` 一级标题=大分类，`##` 二级标题=子分类，`-` 列表项=一道题）：

```markdown
# 数据结构
## 数组
- 两数之和 （考点: 数组）【简单】
- 三数之和 （考点: 数组）【中等】
## 链表
- 反转链表 （考点: 链表）【简单】
```

`QuestionServiceImpl.createQuestionBatch()` 的解析流程（利用 AST + 正则）：

```java
MarkdownAST markdownAST = new MarkdownAST(markdown);
Document document = markdownAST.getMarkdownAST();

// 遍历树的所有节点
for (Node child = document.getFirstChild(); child != null; child = child.getNext()) {
    if (child instanceof Heading parentHeading) {
        if (parentHeading.getLevel() == 1) {
            // 一级标题 → 大分类（没有就新建）
            String name = markdownAST.getHeadingText(parentHeading);
            Category parent = categoryService.findOrCreateCategory(name);
            ...
        }
        // 二级标题 → 子分类
        // 列表项 → 用正则抠出「考点」「难度」「题目名」
        //   考点正则:  [（(]考点\s*[：:]\s*(.*?)[)）]
        //   难度正则:  【(.*?)】
        //   题目名 = 去掉考点和难度剩下的文字
    }
}
```

> **大白话**：这就是 AST 的威力——能轻松知道「这个标题是第几级」「这个列表属于哪个标题」。如果只用字符串处理，要自己数 `#` 的个数、判断缩进关系，非常麻烦。

### 4.6 事情五：图片上传（Markdown 里插图片的配套）

Markdown 里放图片，得先把图片上传到服务器拿到一个 URL，再把 URL 写进 Markdown 的 `![](url)`。

后端链路三个文件：

**① `UploadController.java`** —— 接收请求

```java
@PostMapping("/upload/image")
public ApiResponse<ImageVO> uploadImage(@RequestParam("file") MultipartFile file) {
    return uploadService.uploadImage(file);
}
```

**② `LocalFileServiceImpl.java`** —— 真正把文件存到磁盘（关键校验都在这里）

```java
public String uploadImage(MultipartFile file) {
    if (file == null || file.isEmpty()) throw ...;                    // 空文件
    if (file.getSize() > 10 * 1024 * 1024) throw ...;                 // 超过 10MB
    String ext = ...toLowerCase();                                    // 取后缀
    if (![.jpg,.jpeg,.png,.webp].contains(ext)) throw ...;            // 只允许这几种
    String newFileName = UUID.randomUUID() + ext;                     // 随机文件名防重名
    file.transferTo(new File(uploadDir, newFileName));                // 存盘
    return urlPrefix + "/" + newFileName;                             // 返回 /images/xxx.png
}
```

> **大白话**：后端把图片存到磁盘，返回一个类似 `/images/uuid.png` 的地址。前端拿到地址后，插进 Markdown 变成 `![](/images/uuid.png)`。

到这里，后端的 5 件事讲完了。记住：**存（原文）、折叠（AST 判断）、下载（拼 .md）、导入（AST 解析）、图片（存磁盘返 URL）**。

---

## 5. 前端 Vue3：两个核心组件 + 怎么接线

前端目录在 `frontend-vue/`。跟 Markdown 直接相关的文件：

| 文件 | 作用 |
|---|---|
| `src/components/MarkdownEditor.vue` | 写笔记的「编辑器」（Vditor `ir` 模式 / 或 cherry-markdown 分栏） |
| `src/components/MarkdownRender.vue` | 看笔记的「渲染器」（markdown-it） |
| `src/components/NoteCard.vue` | 笔记卡片（列表里每一篇） |
| `src/components/NoteList.vue` | 笔记列表（循环渲染 NoteCard） |
| `src/views/QuestionView.vue` | 题目详情页（写「我的笔记」的接线页面） |
| `src/api/index.ts` | 前端所有 HTTP 请求都写在这 |

### 5.1 前端用到的三个「外挂库」

前端跟后端不一样，它用**不同的库**分别干「写」和「看」两件事：

- **Vditor**（或 cherry-markdown）：负责「写」。提供工具栏、快捷键、图片粘贴、实时渲染。
- **markdown-it**：负责「看」。把 Markdown 原文转成 HTML 字符串。
- **highlight.js**：给代码块上色（代码高亮）。

> **为什么要分开？** 因为「写」和「看」是两码事：编辑器要的是「交互」（点按钮、插图片、光标跟随、撤销栈），渲染器要的是「把文本变成 HTML」。一个负责输入体验，一个负责输出显示，各司其职。
>
> 而且分开还能省体积：编辑器那几百 KB 只在管理端加载，C 端用户只下载 markdown-it 那几十 KB。

### 5.2 写笔记：MarkdownEditor.vue（cherry-markdown 双栏版）

如果你选的是双栏形态，这个组件本质上是「包了一层 cherry-markdown」：

```vue
<script setup lang="ts">
import { onMounted, onBeforeUnmount, ref, watch, nextTick } from 'vue'
import Cherry from 'cherry-markdown'
import 'cherry-markdown/dist/cherry-markdown.css'
import { authApi } from '@/api'

const props = withDefaults(defineProps<{
  modelValue: string
  height?: string
  uploadable?: boolean
}>(), { height: '420px', uploadable: true })

const emit = defineEmits<{ 'update:modelValue': [value: string] }>()

const wrapRef = ref<HTMLDivElement>()
// 初版这里漏了声明：cherry 必须先声明类型，否则 TS 直接报错
let cherry: Cherry | null = null
let syncing = false

onMounted(() => {
  if (!wrapRef.value) return

  cherry = new Cherry({
    el: wrapRef.value,
    value: props.modelValue ?? '',
    editor: {
      defaultModel: 'edit&preview',   // 左右分屏：左编辑右预览
      height: props.height,
    },
    toolbars: {
      toolbar: ['undo', 'redo', '|',
        { bold: ['bold', 'italic', 'underline', 'strikethrough'] },
        'header', 'list', 'codeTheme',
        { insert: ['image', 'table', 'link'] }, '|',
        'togglePreview', 'fullScreen'],
    },
  })

  // 用户一输入，就把最新文本告诉父组件（实现 v-model）
  cherry.on('afterChange', (text: string) => {
    if (syncing) return
    emit('update:modelValue', text)
  })

  // 用户点「插入图片」，先上传到后端，拿到 URL 再插进正文
  if (props.uploadable) {
    cherry.on('fileUpload', (file: File, callback: (url: string) => void) => {
      authApi.uploadImage(file).then((res) => callback(res.url))
    })
  }
})

// 父组件从外部改了值（比如切换了题目）→ 同步回编辑器
watch(() => props.modelValue, (v) => {
  if (!cherry) return
  if ((v ?? '') === cherry.getValue()) return
  syncing = true
  cherry.setValue(v ?? '')
  nextTick(() => { syncing = false })
})

onBeforeUnmount(() => {
  cherry?.destroy?.()
  cherry = null
})
</script>

<template>
  <div ref="wrapRef" class="km-editor" />
</template>
```

**三个关键点，用大白话讲：**

1. **`v-model` 是怎么实现的？** 父组件写 `<MarkdownEditor v-model="draft" />`，本质是 `:modelValue="draft"` + `@update:modelValue="draft = $event"`。cherry 每次用户敲字触发 `afterChange`，组件就 `emit('update:modelValue', text)`，把新文本回传给父组件。

2. **图片是怎么上传的？** cherry 自带「插入图片」按钮，用户选中图片后触发 `fileUpload` 事件。组件调用 `authApi.uploadImage(file)` 把图片 POST 到后端，后端返回图片 URL，组件再 `callback(res.url)` 告诉 cherry「图片放这个地址」，cherry 自动在正文里插入 `![](/images/xxx.png)`。

3. **防死循环的 `syncing` 标志。** 父组件改 `modelValue` → 组件把值 `setValue` 回编辑器 → 编辑器又触发 `afterChange` → 又 emit 回父组件……会无限循环。所以加个 `syncing` 开关：程序主动 `setValue` 时先置 true，让 `afterChange` 直接 return。
   **注意 `nextTick` 这一步不能省**——`setValue` 触发回调不一定是同步的，立刻置回 false 会漏掉。

### 5.3 写笔记：MarkdownEditorVditor.vue（`ir` 即时渲染版）★

这才是本文的重点，代码和每一行解释放在 **第 7 章**，因为要先把「ir 到底是什么效果」讲清楚，代码才有意义。

### 5.4 看笔记：MarkdownRender.vue（渲染器）

这个组件干的事：**把 Markdown 原文变成漂亮的 HTML，再显示出来**。

> ⚠️ **初版这里有一个安全问题**：`html: true` 允许原文里带原始 HTML 标签，然后又用 `v-html` 直接塞进页面。用户只要在笔记里写 `<img src=x onerror=alert(1)>`，就能在你的页面上执行脚本——这就是典型的存储型 XSS。笔记是「所有用户都能看的公开内容」，这条尤其致命。下面给修正版。

```vue
<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import MarkdownIt from 'markdown-it'
import hljs from 'highlight.js'
import DOMPurify from 'dompurify'
import 'highlight.js/styles/github.css'

const props = withDefaults(defineProps<{
  content: string
  collapsible?: boolean
}>(), { collapsible: false })

const md = new MarkdownIt({
  html: false,      // ★ 关掉原始 HTML —— 这是防 XSS 的第一道闸
  linkify: true,    // 自动把网址变成可点击链接
  breaks: true,     // 换行即换行
  highlight(code, lang) {
    if (lang && hljs.getLanguage(lang)) {
      const highlighted = hljs.highlight(code, { language: lang }).value
      return `<pre class="hljs"><code class="language-${lang}">${highlighted}</code></pre>`
    }
    return `<pre class="hljs"><code>${md.utils.escapeHtml(code)}</code></pre>`
  },
})

// ★ 第二道闸：即使将来开了 html: true，也要过一遍 sanitize 白名单
const html = computed(() =>
  DOMPurify.sanitize(md.render(props.content || ''), {
    ADD_ATTR: ['target', 'rel'],
  })
)

const expanded = ref(!props.collapsible)
watch(() => props.content, () => { expanded.value = !props.collapsible })
</script>

<template>
  <div class="km-markdown-wrap">
    <div
      class="km-markdown"
      :class="{ 'is-collapsed': collapsible && !expanded }"
      v-html="html"
    />
    <button v-if="collapsible && !expanded" class="km-expand" @click="expanded = true">
      展开全文
    </button>
    <button v-if="collapsible && expanded" class="km-expand" @click="expanded = false">
      收起
    </button>
  </div>
</template>

<style scoped>
.km-markdown.is-collapsed {
  max-height: 220px;
  overflow: hidden;
  position: relative;
}
.km-markdown.is-collapsed::after {
  content: '';
  position: absolute;
  left: 0; right: 0; bottom: 0;
  height: 80px;
  background: linear-gradient(to bottom, transparent, #fff);
  pointer-events: none;
}
</style>
```

**四个关键点：**

1. **`md.render()` 干了什么？** 输入 Markdown 原文，输出 HTML 字符串。`# 标题` → `<h1>标题</h1>`。然后用 `v-html` 把这段 HTML 塞进页面。

2. **`html: false` 和 `DOMPurify` 是两层防护，为什么都要？**
   - `html: false` 让 markdown-it 把 `<div>` 这类标签当作纯文本转义掉（输出 `&lt;div&gt;`），根本不会变成 DOM
   - `DOMPurify` 是兜底：将来你为了支持 `<iframe>` 嵌入视频而开了 `html: true`，它能按白名单把危险属性（`onerror`、`javascript:`）剥掉
   - 单靠任何一层都不够稳，两层是标准做法

3. **代码高亮怎么来的？** `highlight` 回调在遇到代码块时被调用，`hljs.highlight()` 返回带 `<span>` 颜色标记的 HTML。**注意 `escapeHtml` 那一行**：没有语言标识的代码块必须转义，否则代码里的 `<` 会破坏 HTML 结构。

4. **折叠怎么做的？** `collapsible` 为 true 时给内容加 `max-height: 220px` + `overflow: hidden`，再盖一层渐变遮罩，下面放「展开全文」按钮。**注意：「要不要折」的判断在后端算好了（`needCollapsed`），前端只负责「折」这个动作。**

> 顺带一提：给每个代码块加「复制」按钮时，不要渲染完再遍历 DOM 插入按钮（会破坏你的 HTML 结构、也会被 `v-html` 重置），改用**事件委托**——在容器上监听 `click`，判断 `e.target.closest('.hljs')` 后读 `textContent` 复制。

### 5.5 接线页面①：QuestionView.vue（写「我的笔记」）

这是「写笔记」的主战场。用户进到某道题的详情页，页面上有一块「我的笔记」：

```vue
<script setup lang="ts">
import { ref, computed } from 'vue'
import MarkdownEditor from '@/components/MarkdownEditor.vue'
import MarkdownRender from '@/components/MarkdownRender.vue'
import { questionApi, noteApi } from '@/api'

const draft = ref('')                       // 编辑中的草稿
const editing = ref(false)                  // 是否正在编辑
const detail = ref<any>(null)

const userNote = computed(() => detail.value?.userNote)
const hasNote = computed(() => !!userNote.value)
const noteId = computed(() => userNote.value?.noteId)
const userNoteContent = computed(() => userNote.value?.content ?? '')

// 进页面就拉题目详情，拿到「我的笔记」原文
async function loadDetail(questionId: number) {
  detail.value = await questionApi.detail(questionId)
  draft.value = userNoteContent.value
}

// 提交：有笔记就更新，没笔记就创建
async function submitNote() {
  const content = draft.value.trim()
  if (!content) return
  if (hasNote.value && noteId.value) {
    await noteApi.update(noteId.value, content)                      // 已有 → 更新
  } else {
    await noteApi.create({ questionId: detail.value.questionId, content }) // 没有 → 新建
  }
  await loadDetail(detail.value.questionId)   // 重新拉，刷新显示
  editing.value = false
}
</script>

<template>
  <!-- 编辑态：显示编辑器 -->
  <MarkdownEditor v-if="editing" v-model="draft" height="420px" :uploadable="true" />

  <!-- 阅读态：显示渲染结果 -->
  <MarkdownRender v-else-if="hasNote" :content="userNoteContent" />
</template>
```

**这段代码说明了一个重要设计：一道题 = 一篇笔记（「我的笔记」是一对一）。**

- 后端 `userGetQuestion` 接口会返回 `userNote`（当前登录用户对这道题的笔记，最多一篇）。
- 前端用 `editing` 状态在「编辑器」和「渲染结果」之间切换。
- 提交时判断 `hasNote`：有就 `update`，没有就 `create`。**同一个按钮，两种行为。**

### 5.6 接线页面②：NoteCard.vue + NoteList.vue（列表展示）

「这道题的笔记」列表页（还有其他用户写的笔记）是这样拼起来的：

```
NoteList.vue（循环）
   └── NoteCard.vue（每一篇）
          ├── 头部：作者头像 + 昵称 + 时间
          ├── 题目标签（可选）
          ├── <MarkdownRender :content="note.content" collapsible />   ← 渲染正文（可折叠）
          ├── 底部：点赞 / 评论 / 收藏
          └── 编辑弹窗里：<MarkdownEditor v-model="editContent" />     ← 作者编辑时用
```

`NoteCard.vue` 里最关键的两行：

```vue
<MarkdownRender :content="note.content" collapsible />   <!-- 展示，可折叠 -->
<MarkdownEditor v-model="editContent" />                 <!-- 编辑弹窗里复用 -->
```

> **一句话总结：整个前端，Markdown 相关的就两个组件——`MarkdownEditor` 管写、`MarkdownRender` 管看。其他页面都是「接线」，决定在什么时候、用什么数据来用这两个组件。**

### 5.7 前端怎么跟后端通信（api/index.ts）

前端所有请求都集中在 `src/api/index.ts`：

```ts
export const noteApi = {
  list(params)            → GET    /api/notes             // 笔记列表（带折叠信息）
  create(payload)         → POST   /api/notes             // 发布笔记 { questionId, content }
  update(noteId, content) → PATCH  /api/notes/{noteId}
  remove(noteId)          → DELETE /api/notes/{noteId}
  download()              → GET    /api/notes/download     // 下载全部笔记
}

export const authApi = {
  uploadImage(file)       → POST   /api/upload/image       // 图片上传
}
```

后端统一返回 `{ code, message, data }` 格式。`code === 200` 表示成功，否则前端弹错误提示。`request()` 函数帮你去掉外壳只取 `data`。

---

## 6. 把流程串起来：一篇笔记的一生

前面分块讲完了，现在用「一篇笔记的一生」把前后端串成一条线。

### 场景 A：用户写一篇新笔记

```
用户打开题目页 QuestionView
   │  GET /api/questions/{id}  →  后端返回 userNote（还没有笔记）
   ▼
点击「写笔记」，editing = true，显示 MarkdownEditor（Vditor ir 模式）
   │  用户打字，屏幕上光标行之外的文字立刻变成成品（用户可能插图片，见场景 C）
   ▼
点「提交笔记」
   │  noteApi.create({ questionId, content })
   ▼
POST /api/notes  →  NoteController.createNote  →  NoteServiceImpl.createNote
   │                                           ① 校验题目存在
   │                                           ② BeanUtils 把 content 拷进 Note
   │                                           ③ noteMapper.insert(note) 存入 MySQL
   ▼
后端返回 { code:200, data:{ noteId } }
   ▼
前端 loadDetail() 重新拉取 → 页面变成阅读态，显示 MarkdownRender 渲染结果
```

**记住：全程存的都是 `content`（Markdown 原文），后端不渲染、不转换。**

### 场景 B：笔记出现在列表页（折叠 + 摘要）

```
有人打开「这道题的笔记」列表 或 个人主页
   │  GET /api/notes?questionId=xxx
   ▼
后端 NoteServiceImpl.getNotes：
   │  ① 查数据库，拿到一堆 Note
   │  ② 批量查作者、题目、点赞/收藏状态（减少 N+1 查询）
   │  ③ 对每篇笔记调 MarkdownUtil.needCollapsed(content)：
   │        - 有图 或 超 250 字 → needCollapsed = true，并算出 displayContent（摘要）
   │        - 否则 → needCollapsed = false
   ▼
后端返回 NoteVO 列表（含 content、needCollapsed、displayContent）
   ▼
前端 NoteList → NoteCard → <MarkdownRender :content="note.content" collapsible />
   │   页面默认折叠（因为 collapsible），点「展开全文」看完整内容
```

> **重点体会分工**：「判断要不要折」这种「算」的活在后端（AST），「把内容折起来/展开」这种「显示」的活在前端（CSS）。后端算好结果，前端照着做。

### 场景 C：笔记里插一张图片

```
用户在编辑器里点「上传图片」，或直接把图片粘贴/拖进编辑区
   │  编辑器触发上传（Vditor 走 upload 回调，cherry 走 fileUpload 事件）
   ▼
MarkdownEditor 调 authApi.uploadImage(file)
   │  POST /api/upload/image（multipart/form-data）
   ▼
UploadController → LocalFileServiceImpl.uploadImage：
   │  ① 校验：非空、≤10MB、后缀只允许 jpg/jpeg/png/webp
   │  ② 用 UUID 生成新文件名（防重名）
   │  ③ 存到服务器磁盘 upload 目录
   ▼
返回 { code:200, data:{ url: "/images/uuid.png" } }
   ▼
编辑器自动在光标处插入 ![](/images/uuid.png)
   ▼
用户继续编辑，最终连同正文一起提交（回到场景 A），图片 URL 作为正文的一部分存进 MySQL
```

**注意：图片文件本身存在磁盘，数据库里只存「图片的 URL 字符串」。**

> Vditor 的 `ir` 模式支持**直接 Ctrl+V 粘贴图片**和**拖拽图片进来**，行为跟 Typora 一致。这一点比很多分栏编辑器顺手，第 7.6 节给配置。

### 场景 D：用户下载全部笔记

```
点「下载笔记」
   │  GET /api/notes/download
   ▼
NoteServiceImpl.downloadNote：
   │  ① 查出当前用户所有笔记
   │  ② 查出分类树（大分类 → 子分类）
   │  ③ 用 StringBuilder 手动拼 Markdown（# 大分类、## 子分类、### 题目+链接、正文）
   ▼
返回一整段拼好的 Markdown 文本，前端拿到后可导出成 .md 文件
```

### 一条总时间线（记住这条线就够了）

```
[前端 写/看] ──JSON──▶ [后端 存/算/存图片] ──SQL──▶ [MySQL 存原文]
     ▲                                                    │
     └──────────────────── 读出来显示 ◀───────────────────┘
```

---

## 7. ★ 重点章：用 Vditor 的 `ir` 模式，做出「仅光标行是源码」

### 7.1 效果到底是什么

先把这个效果说得非常具体，因为它跟「双栏」和「纯所见即所得」都不一样。

假设你在写三段内容，依次敲：

| 你正在做的事 | 屏幕上显示什么 |
|---|---|
| 刚敲下 `# 反转链表` 并回车 | 这一行**在光标离开的瞬间**立刻变成一个**大标题**，`#` 符号消失；光标跳到下一行，下一行是空的 |
| 在第二行敲 `这道题用 **三指针** 法。` 再回车 | 第二行立刻变成**「三指针」加粗**的成品，`**` 消失；光标跳到第三行 |
| 在第三行敲 ``  ```java `` 再回车 | 第三行变成**空代码块**，光标落在代码块里面；**上面两行仍然是渲染好的样子**，只有代码块这一块保持"可编辑"的原始状态 |

**核心机制一句话：**

> 光标所在的那个「节点」（标题/段落/代码块/表格/列表），保持可编辑的源码形态；**光标一旦离开，它立刻被渲染成成品**。屏幕上永远只有一处是源码。

这就是 Vditor 的 `mode: 'ir'`（Instant Rendering，即时渲染）。

一个类比：这跟你在 Typora 里打字的感觉几乎一样，区别是 Typora 做得更彻底（连光标行也不显示 `#`，只显示你敲的字）。

### 7.2 `sv` / `ir` / `wysiwyg` 三种模式对照

Vditor 是唯一一个三种形态都给你的库。`new Vditor(el, { mode: xxx })` 一行切换：

| | `sv`（分栏） | `ir`（即时渲染）★ | `wysiwyg`（所见即所得） |
|---|---|---|---|
| 屏幕上 Markdown 符号 | 全程都在 | **只在光标处** | 全程不在 |
| 屏幕布局 | 左右两栏 | 单栏 | 单栏 |
| 输入体验 | 要盯两边 | 最自然 | 最自然 |
| 表格编辑 | 最好 | 一般（容易跳格） | 一般 |
| 代码块编辑 | 最好 | 偶有缩进异常 | 一般 |
| 长文写作 | 一般 | **最舒服** | 最舒服 |
| 适合 | 技术文档、要精确控语法 | **课程/笔记/博客正文** | 非技术用户、CMS |

**给你的项目的建议：**

```
写「我的笔记」这类自由格式内容   → `ir`
写带大量表格/代码块的技术文档    → 提供 `sv` 给用户自己切
```

好消息是 Vditor 三种模式**切换不用重建实例**，一行 `vditor.setMode('sv')` 就行（工具栏上那几个 `edit-mode` / `both` / `preview` 按钮就是干这个的）。

### 7.3 安装 + 第一个必须解决的坑：CDN 自托管

```bash
npm i vditor
```

**光 npm i 是不够的。** Vditor 的渲染引擎 `lute.min.js`（Rust 编译到 WASM）以及代码高亮、KaTeX、Mermaid 等资源，**默认从 `https://unpkg.com/vditor@版本号` 这个公网 CDN 加载**。这会导致三个问题：

| 问题 | 表现 |
|---|---|
| 内网/离线环境 | 页面白屏，控制台报 `Failed to fetch lute.min.js` |
| 国内网络不稳 | 时快时慢，首次加载几秒 |
| unpkg 挂掉/被墙 | 编辑器直接不可用 |

**解法：把 `node_modules/vditor/dist` 整个拷到 `public/` 下，然后指定 `cdn`。**

```bash
# 用 npm script 做，升级 vditor 后重新拷一遍
mkdir -p public/vditor
cp -r node_modules/vditor/dist/* public/vditor/
```

Windows：
```bash
mkdir -p public/vditor && cp -r node_modules/vditor/dist/* public/vditor/
```

`package.json` 里加一条，省得每次手动：

```json
{
  "scripts": {
    "postinstall": "node -e \"require('fs').cpSync('node_modules/vditor/dist','public/vditor',{recursive:true})\"",
    "dev": "vite",
    "build": "vite build"
  }
}
```

然后组件里写：

```ts
new Vditor(el, {
  cdn: '/vditor',     // ★ 关键：指向你自托管的目录
  // ...
})
```

`/vditor` 会被 Vite 当静态资源目录，`npm run build` 后会原样输出到 `dist/vditor`。**这一步做了，后面 90% 的"白屏""渲染不出来""样式丢失"都不会发生。**

### 7.4 完整组件（可直接复制使用）

`src/components/MarkdownEditorVditor.vue`：

```vue
<script setup lang="ts">
import { onMounted, onBeforeUnmount, ref, watch, nextTick } from 'vue'
import Vditor from 'vditor'
import 'vditor/dist/index.css'

const props = withDefaults(defineProps<{
  modelValue: string
  height?: number
  placeholder?: string
  uploadable?: boolean
  theme?: 'classic' | 'dark'
  /** sv / ir / wysiwyg，默认 ir */
  mode?: 'sv' | 'ir' | 'wysiwyg'
}>(), {
  height: 480,
  placeholder: '开始写笔记…（输入即渲染，光标所在行显示源码）',
  uploadable: true,
  theme: 'classic',
  mode: 'ir',
})

const emit = defineEmits<{
  'update:modelValue': [v: string]
  ready: []
  blur: []
}>()

const el = ref<HTMLDivElement>()
let vditor: Vditor | null = null
let syncing = false          // 防 v-model 死循环
let destroyed = false

/** 从 localStorage 取 token，给上传接口带上鉴权 */
function authHeader(): Record<string, string> {
  const token = localStorage.getItem('token')
  return token ? { Authorization: `Bearer ${token}` } : {}
}

onMounted(() => {
  if (!el.value) return

  vditor = new Vditor(el.value, {
    mode: props.mode,
    value: props.modelValue ?? '',
    height: props.height,
    placeholder: props.placeholder,
    theme: props.theme,
    icon: 'material',
    cdn: '/vditor',                        // ★ 自托管，别用默认 CDN

    cache: { enable: false },              // ★ 关闭本地缓存，避免和后端数据打架
    counter: { enable: true, type: 'markdown' },

    toolbar: [
      'emoji', 'headings', 'bold', 'italic', 'strike', '|',
      'line', 'quote', 'list', 'ordered-list', 'check', '|',
      'code', 'inline-code', 'link', 'table', 'upload', '|',
      'undo', 'redo', '|',
      'edit-mode', 'both', 'preview', '|',
      'fullscreen', 'outline', 'export', 'help',
    ],

    preview: {
      // 代码块高亮（行号对技术笔记很有用）
      hljs: { lineNumber: true, style: 'github' },
      // 数学公式
      math: { engine: 'KaTeX' },
      // Lute 渲染器行为
      markdown: {
        toc: true,          // 生成目录锚点
        mark: true,         // ==高亮== 语法
        autoSpace: true,    // 中英文之间自动加空格
        sanitize: true,     // ★ 必须保持 true，防 XSS
        paragraphBeginningSpace: false,
      },
      // 主题跟随
      theme: { current: props.theme === 'dark' ? 'dark' : 'light' },
    },

    // 图片上传：用内置 url + format，最省事，且支持多文件
    upload: props.uploadable
      ? {
          url: '/api/upload/image',
          fieldName: 'file',
          multiple: false,
          accept: 'image/jpeg,image/png,image/webp,image/gif',
          headers: authHeader(),
          // ★ format 必须返回 Vditor 规定的 JSON 结构，否则图片插不进去
          format: (files: File[], resText: string) => {
            let ok = false
            let url = ''
            let msg = '上传失败'
            try {
              // 后端返回：{ code: 200, message: 'ok', data: { url: '/images/xxx.png' } }
              const res = JSON.parse(resText)
              ok = res.code === 200 && !!res.data?.url
              url = res.data?.url ?? ''
              msg = res.message ?? msg
            } catch {
              msg = '响应不是合法 JSON'
            }
            return JSON.stringify({
              code: ok ? 0 : 1,
              msg: ok ? '' : msg,
              data: {
                errFiles: ok ? [] : files.map((f) => f.name),
                succMap: ok ? { [files[0]?.name ?? 'image']: url } : {},
              },
            })
          },
        }
      : undefined,

    // 用户输入 → 回传给父组件
    input: (value: string) => {
      if (syncing) return
      emit('update:modelValue', value)
    },

    after: () => {
      emit('ready')
    },

    blur: () => {
      emit('blur')
    },
  })
})

// 父组件从外部改值（切换题目、撤销、载入草稿）→ 同步进编辑器
watch(() => props.modelValue, (v) => {
  if (!vditor || destroyed) return
  const next = v ?? ''
  if (next === vditor.getValue()) return   // 内容相同就别动，避免光标跳

  syncing = true
  vditor.setValue(next, false)             // false = 不清空撤销栈
  // ★ 必须 nextTick 再放开，因为 setValue 触发的 input 回调可能异步
  nextTick(() => { syncing = false })
})

onBeforeUnmount(() => {
  destroyed = true
  vditor?.destroy()    // ★ 必须调，否则内存泄漏 + 二次进入出现两个编辑器
  vditor = null
})

/** 暴露几个常用方法给父组件 */
defineExpose({
  getValue: () => vditor?.getValue() ?? '',
  getHTML: () => vditor?.getHTML() ?? '',
  focus: () => vditor?.focus(),
  setMode: (m: 'sv' | 'ir' | 'wysiwyg') => vditor?.setMode(m),
  insertValue: (v: string) => vditor?.insertValue(v, true),
})
</script>

<template>
  <div ref="el" class="km-vditor" />
</template>

<style scoped>
.km-vditor {
  width: 100%;
}
/* Vditor 内部高度靠行内样式控制，这里保证容器不被挤压 */
.km-vditor :deep(.vditor) {
  border-radius: 8px;
}
</style>
```

**这份代码里有五个 `★`，每一个都对应一个真实会踩到的问题：**

| ★ 位置 | 解决什么 |
|---|---|
| `cdn: '/vditor'` | 不用公网 CDN，国内网络也能秒开 |
| `cache: { enable: false }` | 避免编辑器把你的内容存到 localStorage、下次进来显示旧内容 |
| `format: (...)` | 上传回调结构不对 → 图片上传成功但正文里插不进去 |
| `syncing` + `nextTick` | v-model 死循环导致「输入一个字就乱跳」 |
| `vditor.destroy()` | 不销毁 → 来回切页面后编辑器错乱、内存一路涨 |

### 7.5 Vditor 常用 API 速查表

| 方法 | 作用 | `ir` 模式注意 |
|---|---|---|
| `new Vditor(el, options)` | 初始化，`el` 可以是元素也可以是 id 字符串 | — |
| `getValue()` | 取 Markdown 原文 | `ir` 下返回的仍是纯 Markdown |
| `setValue(v, clearStack?)` | 设置内容 | **会触发 `input` 回调**，需要 `syncing` 保护 |
| `getHTML()` | 取渲染后的 HTML | 由 Lute 渲染（不是 markdown-it） |
| `insertValue(v, render?)` | 光标处插入 | `render=true` 插入后立即渲染 |
| `focus()` / `blur()` | 聚焦 / 失焦 | — |
| `disabled()` / `enable()` | 只读切换 | 只读时是纯展示，可当预览用 |
| `getCurrentMode()` | 返回 `'sv'` / `'ir'` / `'wysiwyg'` | — |
| `setMode(m)` | 切换模式，不重建实例 | ★ 三种模式互切就靠它 |
| `setPreviewMode('both'\|'editor'\|'preview')` | 分栏模式下的显示方式 | **`ir` 下无效**（没有两栏） |
| `clearStack()` | 清空撤销栈 | 换题目时清一下，避免"撤销"撤到上一篇 |
| `undo()` / `redo()` | 撤销 / 重做 | — |
| `deleteValue()` | 删除选中内容 | — |
| `getCursorPosition()` | 光标坐标 | — |
| `isUploading()` | 是否正在上传图片 | 提交前判断一下，避免图片还没传完就存了 |
| `tip(msg, timeout?, type?)` | 顶部提示条 | `type`: `'success' \| 'warning' \| 'error'` |
| `destroy()` | 销毁实例 | ★ 必须调 |
| `Vditor.preview(el, md, options)` | **静态渲染** Markdown（不创建编辑器） | 前台展示可用，见 7.10 |

### 7.6 图片上传接后端：两种写法

#### 写法 A：`url` + `format`（推荐，最省事）

就是 7.4 节那份代码。Vditor 自己发请求、自己处理进度，你只需要把后端响应"翻译"成它想要的格式：

```ts
format: (files: File[], resText: string) => {
  // 后端：{ code: 200, message: 'ok', data: { url: '/images/x.png' } }
  const res = JSON.parse(resText)
  const ok = res.code === 200 && !!res.data?.url
  return JSON.stringify({
    code: ok ? 0 : 1,                                   // 0 = 全部成功
    msg: ok ? '' : res.message,
    data: {
      errFiles: ok ? [] : files.map(f => f.name),       // 失败的原始文件名
      succMap: ok ? { [files[0].name]: res.data.url } : {},  // { 原始文件名: 最终 URL }
    },
  })
}
```

**这个 JSON 结构不能改**，`code: 0` 是成功，`succMap` 是「原始文件名 → URL」的映射。结构错了的表现是：Network 面板里上传 200 成功，但编辑器正文里什么都没插进去。

#### 写法 B：`handler` 自定义（要进度条、要多图并发、要加签名时用）

```ts
upload: {
  accept: 'image/*',
  handler: async (files: File[], callback: (urls: string) => void) => {
    const vd = vditor!
    vd.tip('上传中…', 3000)
    const list = Array.from(files)
    const urls: string[] = []
    for (const f of list) {
      const res = await authApi.uploadImage(f)   // 自己封装的上传
      urls.push(res.url)
    }
    callback(urls.join('\n'))                    // 多图用换行分隔
    vd.tip('上传完成', 2000, 'success')
  },
}
```

#### 顺带把「粘贴图片」和「拖拽」打开

`ir` 模式下这俩是自带的——**用户直接 Ctrl+V 截屏往编辑区一粘，图片就自动上传并插入**，跟 Typora 一样。前提是 `upload` 配置了（写法 A 或 B 都行）。

这是 `ir` 模式相比分栏编辑器最实用的一点：学生截屏一道题，直接粘到笔记里，不用点按钮。

### 7.7 七个可选增强

#### ① 目录大纲（右侧浮动）

```ts
new Vditor(el, {
  outline: { enable: true, position: 'right' },
  toolbar: ['outline', /* ... */],
})
```

#### ② 代码块行号 + 主题

```ts
preview: {
  hljs: {
    lineNumber: true,
    style: 'github',      // 换成 'monokai' / 'atom-one-dark' 等
  },
}
```

#### ③ 数学公式（KaTeX）

```ts
preview: {
  math: {
    engine: 'KaTeX',
    inlineDigit: true,    // 行内 $2$ 这种数字也识别
  },
}
```

> 公式资源同样走 `cdn`，所以自托管时 `public/vditor/dist/js/katex` 也得在。

#### ④ Mermaid 流程图

```ts
preview: {
  mermaid: { theme: 'default' },
}
```

````markdown
```mermaid
graph LR
  A[前端 Vue3] --> B[Spring Boot]
  B --> C[(MySQL)]
```
````

#### ⑤ 字数统计（中英文都准）

```ts
counter: { enable: true, type: 'markdown' }
```

`type: 'markdown'` 会忽略语法符号，只数正文字符——比 `value.length` 靠谱得多。

#### ⑥ 自定义工具栏（只留你要的）

```ts
toolbar: [
  'bold', 'italic', 'strike', '|',
  'headings', 'list', 'ordered-list', '|',
  'code', 'link', 'table', 'upload', '|',
  'undo', 'redo', '|',
  'edit-mode', 'fullscreen',
]
```

全部可用的按钮名：`emoji` `headings` `bold` `italic` `strike` `link` `list` `ordered-list` `check` `outdent` `indent` `quote` `line` `code` `inline-code` `insert-before` `insert-after` `upload` `table` `undo` `redo` `fullscreen` `edit-mode` `both` `preview` `outline` `export` `devtools` `info` `help` `br` `code-theme` `content-theme` `|`（分隔线）。

**写错名字不会报错，只是那个按钮不出现**——所以按钮少了先检查拼写。

#### ⑦ 深色主题

```ts
new Vditor(el, {
  theme: 'dark',
  preview: { theme: { current: 'dark' } },
})
```

改成运行时切换：

```ts
vditor.setTheme('dark', 'dark', 'dark', 'dark')
// 参数：编辑器主题、内容主题、代码主题、预览主题
```

### 7.8 十二个坑与解法

| # | 现象 | 原因 | 解法 |
|---|---|---|---|
| 1 | 页面白屏 / 编辑器不渲染，控制台报 `lute.min.js` 404 | 默认从 unpkg CDN 拉资源，网络不通 | 自托管：拷 `dist` 到 `public/vditor`，设 `cdn: '/vditor'` |
| 2 | 输入一个字光标就乱跳、或者内容来回重置 | `v-model` 死循环 | `syncing` 标志 + **`nextTick` 才置回 false** |
| 3 | 切了题目，编辑器里还是上一篇的内容 | `cache.enable` 默认开着，把内容存在 localStorage | `cache: { enable: false }` |
| 4 | 上传成功（Network 显示 200）但正文没插图片 | `format` 返回的 JSON 结构不对 | 严格按 `{code,msg,data:{errFiles,succMap}}` 返回 |
| 5 | 来回切页面后编辑器错乱、卡顿、内存一路涨 | 没调 `destroy()` | `onBeforeUnmount` 里 `vditor.destroy()` |
| 6 | Nuxt/SSR 下报 `window is not defined` | Vditor 依赖 DOM | 只在 `onMounted` 里 `new`；或用 `<ClientOnly>` 包起来 |
| 7 | 高度设置无效，编辑器被压扁 | 容器被父元素 flex 挤压 | 给外层写死 `height` + `min-height: 0` |
| 8 | `ir` 模式下改表格，光标老是跳格 | `ir` 的表格编辑体验确实弱 | 切 `sv` 改表格：`vditor.setMode('sv')` |
| 9 | `ir` 模式下代码块缩进错乱、换行多一行 | Lute 对代码块的即时渲染策略 | 同上，切 `sv`；或在代码块里用 Shift+Tab 调缩进 |
| 10 | 换题目后按 Ctrl+Z，撤销到上一篇的内容 | 撤销栈跨文档保留了 | 换文档时调 `vditor.clearStack()` |
| 11 | 图片在编辑区能显示、发布后 404 | 编辑器用相对路径，页面路由不同导致解析基准变了 | 后端返回**绝对路径**或统一拼 `baseURL` |
| 12 | 用户输入 `<img onerror=...>` 被执行 | `sanitize` 被关掉 | `preview.markdown.sanitize: true`（默认就是 true，别去关它） |

### 7.9 `ir` 模式的体验边界：什么时候别用它

`ir` 很好，但它不是万能的。三个场景建议让用户切到 `sv`：

| 内容类型 | `ir` 表现 | 建议 |
|---|---|---|
| 长文、课程笔记、博客正文 | 很舒服 | **默认 `ir`** |
| 大表格（5 列以上、多行） | 改单元格容易跳，Tab 切换不顺 | 工具栏留 `edit-mode` 让用户切 `sv` |
| 代码块密集（题解、源码讲解） | 缩进、换行偶有异常，粘贴大段代码时体感差 | `sv` 更稳 |
| 移动端编辑 | 单栏反而占优势 | `ir` 更适合手机 |

所以工具栏里保留 `edit-mode` / `both` / `preview` 这三个按钮，让用户自己选——**这是成本最低的兜底方案，比你去猜"该用哪个模式"更靠谱。**

### 7.10 前台渲染一致性：`markdown-it` 还是 `Vditor.preview`

这是用了 Vditor 之后冒出来的新问题，必须知道。

**根因：Vditor 的渲染引擎是 Lute（Rust 编译成 WASM），不是 markdown-it。**

所以同一份 Markdown，Vditor 编辑器里看到的和 markdown-it 渲染出来的，**细节会有差异**：段落间距、中英文自动空格、表格对齐、脚注、列表缩进、`==高亮==` 语法……都不一样。

三条路，各有取舍：

| 方案 | 前台额外体积 | 与编辑器预览一致 | 适合 |
|---|---|---|---|
| **A. 前台用 markdown-it** | 约 30KB gzip | ❌ 有细节差异 | **C 端首屏敏感**（你现在这个场景） |
| **B. 前台用 `Vditor.preview()`** | 要加载 Lute WASM 等（几百 KB 量级） | ✅ 完全一致 | 后台、内部工具、内容页不追求首屏速度 |
| **C. 后端渲染，存两份** | 0 | ❌（但"发布时看到的就是最终效果"） | 读多写少、SEO 要求高 |

#### 方案 A（推荐给你的前台）：继续用 markdown-it

就是 5.4 节那个组件。代价是"编辑器里看到的"和"学员看到的"有细微差异，收益是 C 端只下载 30KB。

#### 方案 B：`Vditor.preview()` 静态渲染

```vue
<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import Vditor from 'vditor'
import 'vditor/dist/index.css'

const props = defineProps<{ content: string }>()
const el = ref<HTMLDivElement>()

function render() {
  if (!el.value) return
  Vditor.preview(el.value, props.content || '', {
    cdn: '/vditor',
    mode: 'light',
    hljs: { style: 'github' },
    math: { engine: 'KaTeX' },
    markdown: { toc: true, mark: true, autoSpace: true, sanitize: true },
    theme: { current: 'light' },
  })
}

onMounted(render)
watch(() => props.content, render)
</script>

<template>
  <div ref="el" />
</template>
```

它不创建编辑器，只做「Markdown → DOM」，但用的是**和编辑器同一个引擎**，所以视觉完全一致。

#### 方案 C：后端渲染存两份

```java
// 存笔记时顺手渲染一份 HTML（Flexmark 也能渲染）
note.setContent(markdown);                                  // 原文，永远保留
note.setContentHtml(MarkdownUtil.renderToHtml(markdown));   // 渲染结果，给前台直出
```

前台 `v-html="note.contentHtml"` 直出，零体积、零解析。代价是数据库多一列、换渲染引擎要全量重刷。

**给你的项目的结论：现在用方案 A（markdown-it），等笔记内容量大了、或者要做 SEO，再升级到方案 C。**

### 7.11 双编辑器热切换（同一套 `v-model` 接口）

前面说了「编辑器将来换了，业务代码不用改」。实现方式是**定义一个门面组件**，把 cherry 版和 Vditor 版藏在后面。

两个组件必须实现**完全相同的对外契约**：

```ts
// props：modelValue / height / placeholder / uploadable
// emits：'update:modelValue' / 'ready' / 'blur'
```

`src/components/MarkdownEditor.vue`（门面）：

```vue
<script setup lang="ts">
import { ref, computed } from 'vue'
import MarkdownEditorVditor from './MarkdownEditorVditor.vue'
import MarkdownEditorCherry from './MarkdownEditorCherry.vue'

const props = withDefaults(defineProps<{
  modelValue: string
  height?: number | string
  placeholder?: string
  uploadable?: boolean
}>(), { height: 480, placeholder: '开始写…', uploadable: true })

const emit = defineEmits<{
  'update:modelValue': [v: string]
  ready: []
  blur: []
}>()

/** 'vditor' | 'cherry'，可以做成用户偏好存 localStorage */
const engine = ref<'vditor' | 'cherry'>('vditor')

const editorComp = computed(() =>
  engine.value === 'vditor' ? MarkdownEditorVditor : MarkdownEditorCherry
)

const model = computed({
  get: () => props.modelValue,
  set: (v: string) => emit('update:modelValue', v),
})
</script>

<template>
  <div class="km-editor-facade">
    <div class="km-editor-switch">
      <label>
        <input v-model="engine" type="radio" value="vditor" />
        即时渲染（光标行显示源码）
      </label>
      <label>
        <input v-model="engine" type="radio" value="cherry" />
        左右分栏
      </label>
    </div>

    <component
      :is="editorComp"
      v-model="model"
      :height="height"
      :placeholder="placeholder"
      :uploadable="uploadable"
      @ready="emit('ready')"
      @blur="emit('blur')"
    />
  </div>
</template>
```

切换时 Vditor 会 `destroy()`、cherry 会重新 `new`，内容靠 `v-model` 传递，无缝衔接。

**这就是「接口设计」的价值：QuestionView、NoteCard 里那些页面代码，一行都不用改。**

---

## 8. 记忆口诀 + 常见疑问

### 8.1 三句口诀（背下来，全懂）

1. **前端 = 写（Vditor / cherry）+ 看（markdown-it）**
2. **后端 = 存（原文入 MySQL）+ 算（Flexmark 解析 AST）+ 存图片（磁盘返 URL）**
3. **存的是纯文本，看的时候才变成 HTML。**

### 8.2 常见疑问

**Q1：数据库里到底存的是什么？**

存的是 `content` 字段，也就是 Markdown **纯文本原文**（带 `#`、`**`、代码块符号、`![](url)` 这些符号）。不存渲染后的 HTML。

**Q2：为什么后端和前端各用一套 Markdown 库？**

两边目的不同：

- 后端用 **Flexmark**，目的是「**解析成树做判断**」（有没有图、截摘要、导入题目），它其实不负责渲染给用户看。
- 前端用 **markdown-it**，目的是「**把原文变成 HTML 显示**」。

打个比方：后端是「质检员」，把文字拆开检查；前端是「排版印刷」，把文字印出来。各干各的。

**Q3：`ir` 模式和「所见即所得」到底差在哪？**

- `ir`：光标所在的那一块**显示源码**，其他部分渲染成成品 → 你随时能改语法
- `wysiwyg`：**任何地方都不显示源码**，`##` 敲下去直接变成标题 → 更省心，但改语法不方便

`ir` 是这两者之间的折中，也是最符合"写 Markdown 的人"直觉的形态。

**Q4：为什么用了 Vditor 之后，编辑器里看到的和前台显示的有细微差别？**

因为 Vditor 用 **Lute**（Rust/WASM）渲染，前台用 **markdown-it**（JS）渲染，两个引擎实现细节不同（中英文空格、段落间距、表格对齐等）。三条解法见 7.10 节，最省体积的是接受差异、继续用 markdown-it。

**Q5：为什么列表页要把长笔记折起来？**

性能 + 体验。列表一页可能几十篇笔记，如果每篇都完整渲染，页面会又长又卡。所以后端算出「超 250 字或有图」就标记折叠，前端只显示一段摘要（或折到 220px），用户想看再点「展开全文」。

**Q6：图片存哪了？为什么文件名是一串 UUID？**

图片文件存在后端服务器的磁盘（`upload.path` 配置的目录），数据库里只存 URL。用 `UUID` 重命名是为了防止两个用户上传同名图片互相覆盖。

**Q7：`needCollapsed` 和 `displayContent` 是干嘛的？**

这是后端在列表接口里顺手算好的两个字段：

- `needCollapsed`：true 表示前端要折叠。
- `displayContent`：折叠时显示的摘要（前 250 字的标题+段落文字）。

前端不用自己解析 Markdown，直接照着这两个字段显示即可。

**Q8：一道题能写几篇笔记？**

「我的笔记」是一对一（一道题、一个用户最多一篇，后端用 `findByAuthorIdAndQuestionId` 查）。但「这道题的笔记」列表里是**所有用户**对这道题的笔记，可以有很多篇。

**Q9：`html: false` 之后，我还想支持嵌入视频/iframe 怎么办？**

不要直接开 `html: true`。用**白名单形式的插件**，或者渲染后让 `DOMPurify` 放行指定的标签和属性：

```ts
DOMPurify.sanitize(html, {
  ADD_TAGS: ['iframe'],
  ADD_ATTR: ['allowfullscreen', 'frameborder'],
})
```

只放行 `iframe` 的 `src` 域名白名单（B 站、YouTube），别放行任意来源。

**Q10：为什么写笔记时"预览"和"发布后"的样式不一样？**

编辑器的 CSS 和前台页面的 CSS 是两套。想统一，要么把编辑器的 `content-theme` 换成你自己写的样式，要么前台也套一份 Vditor 的内容样式：

```ts
import 'vditor/dist/index.css'   // 前台也引它，只为了 .vditor-reset 那套内容样式
// 容器加 class="vditor-reset"
```

---

## 9. 文件速查表

### 9.1 前端（frontend-vue/）

| 文件 | 作用 | 关键点 |
|---|---|---|
| `src/components/MarkdownEditor.vue` | 编辑器门面 | 可在 Vditor / cherry 之间切换，对外统一 `v-model` |
| `src/components/MarkdownEditorVditor.vue` | 写笔记（`ir` 即时渲染） | `mode: 'ir'`、`cdn` 自托管、`syncing` 防循环、`destroy` |
| `src/components/MarkdownEditorCherry.vue` | 写笔记（双栏备用） | `edit&preview`、`fileUpload` 上传图片 |
| `src/components/MarkdownRender.vue` | 看笔记的渲染器 | markdown-it + highlight.js + DOMPurify + 折叠 |
| `src/components/NoteCard.vue` | 单篇笔记卡片 | 复用上面两个组件，点赞/评论/收藏 |
| `src/components/NoteList.vue` | 笔记列表 | 循环渲染 NoteCard，分页 |
| `src/views/QuestionView.vue` | 题目详情页 | 「我的笔记」的写/改/删接线 |
| `src/api/index.ts` | 所有 HTTP 请求 | noteApi、authApi 等 |
| `src/api/http.ts` | axios 封装 | 统一处理 code/200、token、错误提示 |
| `public/vditor/` | **Vditor 静态资源（自托管）** | 从 `node_modules/vditor/dist` 拷来，别漏 |

### 9.2 后端（backend/src/main/java/com/kama/notes/）

| 文件 | 作用 | 关键点 |
|---|---|---|
| `utils/MarkdownAST.java` | Markdown 解析成 AST | Flexmark，extractIntroduction/shouldCollapse/extractImages |
| `utils/MarkdownUtil.java` | AST 的简单封装 | needCollapsed/extractIntroduction（250 字阈值） |
| `controller/NoteController.java` | 笔记接口 | /api/notes 增删改查、下载 |
| `service/impl/NoteServiceImpl.java` | 笔记业务 | 存原文、折叠摘要、下载拼 .md |
| `service/impl/QuestionServiceImpl.java` | 题目业务 | createQuestionBatch 批量导入（AST + 正则） |
| `controller/UploadController.java` | 图片上传接口 | /api/upload/image |
| `service/impl/LocalFileServiceImpl.java` | 图片落盘 | 校验大小/后缀、UUID 重命名、返回 URL |
| `model/vo/note/NoteVO.java` | 笔记返回对象 | content/needCollapsed/displayContent |

### 9.3 关键接口一览

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/notes` | 笔记列表（带折叠/摘要） |
| POST | `/api/notes` | 发布笔记 |
| PATCH | `/api/notes/{noteId}` | 修改笔记 |
| DELETE | `/api/notes/{noteId}` | 删除笔记 |
| GET | `/api/notes/download` | 下载全部笔记（拼 .md） |
| POST | `/api/upload/image` | 上传图片 |
| GET | `/api/questions/{id}` | 题目详情（含我的笔记 userNote） |

---

## 10. 结尾总结

看到这里，你应该能回答这四个问题：

1. **Markdown 是什么？** 一种用纯文本表达排版的方式，存的是原文，看的时候才渲染成 HTML。
2. **编辑器有几种形态？** 分栏（sv）、即时渲染（ir）、纯所见即所得（wysiwyg）。`ir` 的效果是「光标行显示源码，其他行已渲染」。
3. **前端干什么？** 用 `MarkdownEditor`（Vditor `ir` / cherry 分栏）写、用 `MarkdownRender`（markdown-it + DOMPurify）看。
4. **后端干什么？** 存原文、用 Flexmark 解析 AST 做判断（折叠/摘要/导入）、存图片返 URL。

> 一句话收尾：**前端负责「写和看」，后端负责「存和算」，中间靠 JSON 传一段纯文本 Markdown。** 搞懂这条主线，这个项目的 Markdown 功能你就全部看明白了。

---

## 附：上线前自查清单

```
□ public/vditor/ 已存在，cdn 指向 /vditor（不用公网 CDN）
□ MarkdownEditorVditor 有 destroy()，无内存泄漏
□ syncing + nextTick 保护已写，输入不乱跳
□ cache.enable = false，切题不显示旧内容
□ upload.format 返回 {code,msg,data:{errFiles,succMap}}
□ preview.markdown.sanitize = true（不要关）
□ 前台 MarkdownRender 用 html:false + DOMPurify 双保险
□ 代码块高亮对无语言标识的代码块做了 escapeHtml
□ 图片路径是绝对路径，换路由不会 404
□ 工具栏保留 edit-mode，用户可切 sv 编辑大表格
□ iPhone Safari 上试过粘贴图片（ir 模式的核心体验）
```
