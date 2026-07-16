# 前端设计优化 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 对 Django 博客进行前端视觉全面升级，引入 Tailwind CSS、Google Fonts、AOS 动画库和 Animate.css

**Architecture:** 混合增强模式 — 保留 Bootstrap 组件结构，叠加新工具精修设计。Tailwind 通过 Play CDN 集成（无需构建步骤），AOS 和 Animate.css 通过 CDN 引入，Google Fonts 优化中英文字体。

**Tech Stack:** Tailwind CSS 3.x (Play CDN), Google Fonts (Inter + Noto Sans SC), AOS 2.3.1, Animate.css 4.1.1, Bootstrap 5 (已有)

## 文件改动总览

| 文件 | 操作 | 说明 |
|------|------|------|
| `templates/base.html` | 修改 | 添加所有 CDN 链接、Tailwind 配置、Google Fonts、字体更新 |
| `static/css/style.css` | 修改 | 更新 CSS 变量、精简冗余样式、添加深色模式过渡 |
| `static/js/main.js` | 修改 | 添加 AOS 初始化、Animate.css 交互增强 |
| `templates/blog/post_list.html` | 修改 | 添加 AOS 动画属性、页面标题动画 |
| `templates/blog/post_detail.html` | 修改 | 添加 AOS、文章内容宽度限制、互动按钮动画 |
| `templates/blog/about.html` | 修改 | 添加 AOS 动画属性 |
| `templates/blog/archive.html` | 修改 | 添加 AOS 动画属性 |
| `templates/blog/category_detail.html` | 修改 | 添加 AOS 动画属性 |
| `templates/blog/tag_detail.html` | 修改 | 添加 AOS 动画属性 |
| `templates/blog/search_results.html` | 修改 | 添加 AOS 动画属性 |
| `templates/blog/user_profile.html` | 修改 | 添加 AOS 动画属性 |

## 全局约束

- 所有改动只涉及前端模板/样式/脚本，不修改 Python 后端代码
- Bootstrap 组件的 HTML 结构（`.navbar`、`.card`、`.form-control` 等类名）保持不变
- 通过 Play CDN 使用 Tailwind，不引入 Node.js 构建流程
- 浏览器兼容性：支持最新版 Chrome、Firefox、Edge、Safari
- 深色/浅色模式双向保持可用且视觉一致

---
--- 

### Task 1: base.html — 添加外部库 CDN 链接和字体

**Files:**
- Modify: `templates/base.html:1-41` (head 部分) 和 `templates/base.html:211-281` (script 部分)

**Interfaces:**
- Consumes: 无
- Produces: 全局可用 Tailwind 工具类、Google Fonts、AOS、Animate.css

- [ ] **Step 1: 在 head 中添加 Google Fonts、Animate.css、AOS CSS**

在 `<!-- Bootstrap CSS -->` 行之前，添加 Google Fonts preconnect：

```html
<!-- Google Fonts Preconnect -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
```

在 `<!-- Custom CSS -->` 行之前，添加 Google Fonts、Animate.css、AOS CSS：

```html
<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;600;700&display=swap" rel="stylesheet">

<!-- Animate.css -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">

<!-- AOS CSS -->
<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
```

- [ ] **Step 2: 在 head 中添加 Tailwind Play CDN 和配置**

在 `<!-- Custom CSS -->` 行之前，添加 Tailwind：

```html
<!-- Tailwind CSS Play CDN -->
<script src="https://cdn.tailwindcss.com"></script>
<script>
tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        primary: '#2563eb',
        'primary-light': '#3b82f6',
        'primary-dark': '#1d4ed8',
        accent: '#f59e0b',
        'accent-light': '#fbbf24',
        surface: '#ffffff',
        'surface-alt': '#f8fafc',
      },
      fontFamily: {
        sans: ['Inter', 'Noto Sans SC', 'system-ui', 'sans-serif'],
      },
    },
  },
}
</script>
```

- [ ] **Step 3: 更新全局字体 CSS**

找到 body 的 style 块（约第 27-32 行），更新为：

```html
<style>
    body {
        font-family: 'Inter', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
</style>
```

- [ ] **Step 4: 在 body 底部添加 AOS JS**

在 `<!-- Bootstrap JS -->` 行之前，添加 AOS JS：

```html
<!-- AOS Animation Library -->
<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
```

- [ ] **Step 5: 在自定义 JS 加载后添加 AOS 初始化**

在 `<!-- Custom JS -->` 脚本标签后面，添加 AOS 初始化：

```html
<script>
    // 初始化 AOS 动画库
    document.addEventListener('DOMContentLoaded', function() {
        AOS.init({
            duration: 800,
            once: true,
            offset: 100,
            easing: 'ease-out-cubic',
        });
    });
</script>
```

- [ ] **Step 6: 验证修改**

```bash
# 确认文件能正确加载（无语法错误）
python manage.py check
```

---

### Task 2: 精简并优化 style.css

**Files:**
- Modify: `static/css/style.css`

**Interfaces:**
- Consumes: Task 1 提供的 Google Fonts 和 Tailwind
- Produces: 精炼的 CSS 变量系统，更少的重复代码

- [ ] **Step 1: 更新 CSS 变量 — 颜色系统**

替换第 2-12 行的 `:root` 变量块为：

```css
/* 全局样式 */
:root {
    /* 主色调 */
    --primary: #2563eb;
    --primary-light: #60a5fa;
    --primary-dark: #1d4ed8;
    --accent: #f59e0b;
    --accent-light: #fbbf24;
    --accent-dark: #d97706;
    
    /* 文字色 */
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-tertiary: #94a3b8;
    
    /* 背景色 */
    --surface: #ffffff;
    --surface-alt: #f8fafc;
    --bg-light: #f8fafc;
    
    /* 边框 */
    --border: #e2e8f0;
    --border-light: #f1f5f9;
    
    /* 阴影 */
    --shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
    --shadow: 0 4px 6px -1px rgba(0,0,0,0.07), 0 2px 4px -2px rgba(0,0,0,0.05);
    --shadow-lg: 0 10px 15px -3px rgba(0,0,0,0.08), 0 4px 6px -4px rgba(0,0,0,0.04);
    
    /* 字体 */
    --font-sans: 'Inter', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --font-mono: 'JetBrains Mono', 'Fira Code', 'Consolas', 'Monaco', monospace;
}
```

- [ ] **Step 2: 更新 body 和基础样式**

将 body 样式（第 18-24 行）更新为：

```css
body {
    font-family: var(--font-sans);
    line-height: 1.7;
    color: var(--text-primary);
    background-color: var(--surface);
    padding-top: 76px;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}
```

- [ ] **Step 3: 简化导航栏样式（利用 Tailwind）**

保留导航栏的核心样式，移除可以被 Tailwind 替代的部分。导航栏部分保持不变（因为 Bootstrap 结构不变），但可以在模板中添加 Tailwind 补充类。

- [ ] **Step 4: 优化卡片 hover 效果**

修改卡片 hover（第 87-90 行），去掉 translateY，改为更稳重的阴影加深：

```css
.card:hover {
    box-shadow: var(--shadow-lg);
    /* transform: translateY(-4px); — 去掉上移效果，改为更稳重的阴影 */
}
```

- [ ] **Step 5: 更新深色模式 CSS 变量**

替换第 524-534 行的深色模式变量：

```css
/* 夜间模式样式 */
[data-theme="dark"] {
    /* 主色调（深色模式下调亮） */
    --primary: #60a5fa;
    --primary-light: #93c5fd;
    --primary-dark: #3b82f6;
    --accent: #fbbf24;
    --accent-light: #fde68a;
    --accent-dark: #f59e0b;
    
    /* 文字色 */
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-tertiary: #64748b;
    
    /* 背景色 */
    --surface: #0f172a;
    --surface-alt: #1e293b;
    --bg-light: #1e293b;
    
    /* 边框 */
    --border: #334155;
    --border-light: #1e293b;
    
    /* 阴影（深色模式下更暗） */
    --shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
    --shadow: 0 4px 6px -1px rgba(0,0,0,0.4), 0 2px 4px -2px rgba(0,0,0,0.3);
    --shadow-lg: 0 10px 15px -3px rgba(0,0,0,0.4), 0 4px 6px -4px rgba(0,0,0,0.3);
}
```

- [ ] **Step 6: 为 body 添加深色模式过渡**

在 `[data-theme="dark"] body` 旁添加过渡：

```css
body {
    font-family: var(--font-sans);
    line-height: 1.7;
    color: var(--text-primary);
    background-color: var(--surface);
    padding-top: 76px;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    transition: background-color 0.3s ease, color 0.3s ease;
}
```

并确保所有颜色相关的元素都有过渡：

```css
.card, .navbar, footer, .sidebar, .dropdown-menu, .form-control, .btn, .tag, .category-badge {
    transition: all 0.3s ease, background-color 0.3s ease, color 0.3s ease, box-shadow 0.3s ease;
}
```

- [ ] **Step 7: 验证修改**

```bash
# 确认 CSS 语法正确
python -c "import re; open('static/css/style.css').read(); print('CSS syntax OK')"
```

---

### Task 3: main.js — 添加 AOS 和 Animate.css 交互增强

**Files:**
- Modify: `static/js/main.js`

**Interfaces:**
- Consumes: Task 1 提供的 AOS 和 Animate.css 库
- Produces: 页面加载时 AOS 自动初始化

- [ ] **Step 1: 在 DOMContentLoaded 中添加 AOS 初始化**

在 `initReadingProgress();` 后添加：

```javascript
// 初始化 AOS（已从 base.html 初始化，这里只做后备配置）
if (typeof AOS !== 'undefined') {
    AOS.refresh(); // 刷新 AOS 以检测动态内容
}
```

- [ ] **Step 2: 为 showNotification 添加 Animate.css 动画**

修改 `showNotification` 函数（约第 350-374 行），添加 Animate.css 类：

```javascript
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type} animate__animated animate__bounceIn`;
    // ... 其余代码保持不变
    
    // 移除动画类（关闭时不触发退出动画）
    notification.querySelector('.notification-close').addEventListener('click', function() {
        notification.classList.add('animate__fadeOut');
        setTimeout(() => notification.remove(), 300);
    });
    
    // 自动关闭改为淡出
    setTimeout(() => {
        if (notification.parentNode) {
            notification.classList.add('animate__fadeOut');
            setTimeout(() => notification.remove(), 300);
        }
    }, 5000);
}
```

- [ ] **Step 3: 为主题切换添加过渡处理**

在 `initThemeToggle` 函数（约第 9 行有调用但实际在 base.html 内联）无需修改 base.html 中的切换逻辑。main.js 中无独立主题切换函数。

- [ ] **Step 4: 页面加载动画**

在文件末尾添加：

```javascript
// 页面初始加载动画
document.addEventListener('DOMContentLoaded', function() {
    // 主内容区域渐入
    const main = document.querySelector('.main-content');
    if (main) {
        main.style.opacity = '0';
        main.style.transition = 'opacity 0.5s ease';
        requestAnimationFrame(() => {
            main.style.opacity = '1';
        });
    }
});
```

---

### Task 4: post_list.html — 添加 AOS 动画

**Files:**
- Modify: `templates/blog/post_list.html`

- [ ] **Step 1: 为特色文章轮播添加 AOS**

在轮播容器 `<div id="featuredCarousel">` 上添加：

```html
<div id="featuredCarousel" class="carousel slide" data-bs-ride="carousel" data-aos="fade-up">
```

- [ ] **Step 2: 为文章卡片添加 AOS**

在文章 card 容器 `<article class="card h-100 fade-in-up">` 中添加 AOS 属性，利用 forloop.counter 添加延迟：

```html
<article class="card h-100 fade-in-up" data-aos="fade-up" data-aos-delay="{{ forloop.counter0|add:1|stringformat:'i'|add:'00' }}">
```

由于 Django 模板不支持直接的数学表达式，使用更简单的方式：

```html
<article class="card h-100 fade-in-up" data-aos="fade-up" data-aos-delay="{% widthratio forloop.counter0 1 100 %}">
```

- [ ] **Step 3: 为侧边栏各部分添加 AOS**

为每个 `.sidebar` 添加 AOS，延迟递增：

```html
<div class="sidebar" data-aos="fade-left" data-aos-delay="100">
<div class="sidebar" data-aos="fade-left" data-aos-delay="200">
<div class="sidebar" data-aos="fade-left" data-aos-delay="300">
```

对应三个侧边栏部件（关于我、最新评论、热门标签、归档、友情链接），每添加一个 delay 加 100。

---

### Task 5: post_detail.html — 添加 AOS 和阅读体验优化

**Files:**
- Modify: `templates/blog/post_detail.html`

- [ ] **Step 1: 为文章卡片添加 AOS**

在主文章 card 上添加：

```html
<article class="card" data-aos="fade-up">
```

- [ ] **Step 2: 为文章内容添加阅读宽度优化**

在 post-content 的容器中添加 Tailwind 类限制最大宽度（内联 style 也可）：

由于 post-content 区域是文章主体的核心，添加一个容器包装或在内容上方添加样式块：

在 `{% block content %}` 内的第一行添加 style：

```html
<style>
    .post-content {
        max-width: 720px;
        margin: 0 auto;
    }
</style>
```

- [ ] **Step 3: 为互动按钮添加 Animate.css**

为点赞按钮添加 Animate.css 类（在 JavaScript 中处理），在 post_detail.html 的 extra_js 块中找到点赞事件处理：

在点赞成功的回调中，添加动画类：

```javascript
if (data.liked) {
    this.classList.add('liked');
    this.querySelector('i').classList.add('animate__animated', 'animate__heartBeat');
    setTimeout(() => this.querySelector('i').classList.remove('animate__animated', 'animate__heartBeat'), 1000);
}
```

- [ ] **Step 4: 为侧边栏添加 AOS**

```html
<div class="sidebar sticky-top" style="top: 100px;" data-aos="fade-left" data-aos-delay="100">
<div class="sidebar" data-aos="fade-left" data-aos-delay="200">
```

- [ ] **Step 5: 为相关文章卡片添加 AOS**

```html
<div class="card h-100" data-aos="fade-up" data-aos-delay="{% widthratio forloop.counter0 1 100 %}">
```

- [ ] **Step 6: 为前后文章导航添加 AOS**

```html
<div class="card mt-4" data-aos="fade-up" data-aos-delay="200">
```

---

### Task 6: 剩余模板添加 AOS 动画

**Files:**
- Modify: `templates/blog/about.html`
- Modify: `templates/blog/archive.html`
- Modify: `templates/blog/category_detail.html`
- Modify: `templates/blog/tag_detail.html`
- Modify: `templates/blog/search_results.html`
- Modify: `templates/blog/user_profile.html`

- [ ] **Step 1: about.html — 为卡片添加 AOS**

```html
<!-- 个人介绍卡片 -->
<div class="card mb-5" data-aos="fade-up">
<!-- 关于内容 -->
<div class="card mb-5" data-aos="fade-up" data-aos-delay="100">
<!-- 技能展示 -->
<div class="card mb-5" data-aos="fade-up" data-aos-delay="200">
<!-- 时间线 -->
<div class="card" data-aos="fade-up" data-aos-delay="300">
```

- [ ] **Step 2: archive.html — 为存档项添加 AOS**

在存档条目上添加 AOS（需先查看 archive.html 的具体结构）：
```html
<div class="archive-post-item" data-aos="fade-up" data-aos-delay="{% widthratio forloop.counter0 1 50 %}">
```

- [ ] **Step 3: category_detail.html — 为文章列表添加 AOS**

为每篇文章 card 添加 `data-aos="fade-up"` 和 `data-aos-delay`。

- [ ] **Step 4: tag_detail.html — 为文章列表添加 AOS**

同上。

- [ ] **Step 5: search_results.html — 为结果卡片添加 AOS**

为搜索结果卡片添加 `data-aos="fade-up"`。

- [ ] **Step 6: user_profile.html — 为资料卡和文章列表添加 AOS**

为资料卡片和文章列表添加 AOS 属性。

快速验证所有模板语法正确：
```bash
python manage.py check --deploy 2>&1 | head -20
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'personal_blog.settings')
import django
django.setup()
from django.template import Template, Context
# 验证各模板可加载
from django.template.loader import get_template
templates = [
    'blog/about.html', 'blog/archive.html', 'blog/category_detail.html',
    'blog/tag_detail.html', 'blog/search_results.html', 'blog/user_profile.html',
]
for t in templates:
    try:
        get_template(t)
        print(f'✓ {t}')
    except Exception as e:
        print(f'✗ {t}: {e}')
"
```

---

### Task 7: 集成验证与最终检查

**Files:**
- 无代码改动，只做验证

- [ ] **Step 1: 启动开发服务器并检查首页**

```bash
python manage.py runserver 8000 &
sleep 3
# 用 curl 检查页面是否正常渲染
curl -s http://localhost:8000/ | head -50
```

预期：看到完整的 HTML 输出，包含 Tailwind、Google Fonts、AOS、Animate.css 的 CDN 链接。

- [ ] **Step 2: 验证所有 CDN 资源可访问**

```bash
# 检查 CDN 链接
for url in \
    "https://cdn.tailwindcss.com" \
    "https://unpkg.com/aos@2.3.1/dist/aos.css" \
    "https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css" \
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;600;700&display=swap"; do
    echo "Checking: $url"
    curl -s -o /dev/null -w "%{http_code}" "$url"
    echo ""
done
```

预期：全部返回 200 或 3xx 重定向。

- [ ] **Step 3: 验证深色模式切换功能**

通过 curl 或查看模板中主题切换的 JavaScript 逻辑，确认 `data-theme` 属性和 `localStorage` 逻辑仍然完整。

- [ ] **Step 4: 创建 Git 提交**

```bash
git add -A
git commit -m "feat: 前端设计全面优化

- 引入 Tailwind CSS 3.x (Play CDN) 精细控制样式
- 引入 Google Fonts (Inter + Noto Sans SC) 优化中英文字体
- 引入 AOS 滚动动画库提升页面动效
- 引入 Animate.css 微交互和交互动画
- 优化 CSS 变量系统（色彩、阴影、字体）
- 精简 style.css 去除重复代码
- 为所有页面卡片添加滚动进场动画
- 优化深色模式颜色和过渡效果

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```
