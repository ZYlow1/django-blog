# 前端设计优化方案

## 概述

对 Django 博客前端进行全面视觉升级，引入 Tailwind CSS、Google Fonts、AOS 动画库和 Animate.css，在保持现有 Bootstrap 组件结构的基础上精细化设计。

## 目标

- 提升整体视觉品质（排版、色彩、间距、卡片样式）
- 增加滚动动画和微交互，提升浏览体验
- 优化文章阅读体验
- 保持 Bootstrap 组件结构不变，降低改动风险

## 方案：混合增强模式

保留 Bootstrap 的组件结构（导航栏、卡片、轮播、表单、分页等），引入新工具精修设计。

## 第三方库集成

### 1. Tailwind CSS 3.x（Play CDN）

使用 Play CDN，无需 Node.js 构建步骤：

```html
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

### 2. Google Fonts

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;600;700&display=swap" rel="stylesheet">
```

- Inter 用于英文字体（标题和正文）
- Noto Sans SC 用于中文字体
- 通过 font-family 组合 `'Inter', 'Noto Sans SC', sans-serif` 自动按字符选择

### 3. AOS（Animate On Scroll）

```html
<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
```

```js
AOS.init({
  duration: 800,
  once: true,
  offset: 100,
});
```

### 4. Animate.css

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">
```

## 排版系统

| 级别 | 字体组合 | 字重 | 字号 | 行高 |
|------|---------|------|------|------|
| H1 | Inter / Noto Sans SC | 700 | 2rem (32px) | 1.3 |
| H2 | Inter / Noto Sans SC | 600 | 1.5rem (24px) | 1.35 |
| H3 | Inter / Noto Sans SC | 600 | 1.25rem (20px) | 1.4 |
| H4 | Inter / Noto Sans SC | 600 | 1.125rem (18px) | 1.4 |
| 正文 | Inter / Noto Sans SC | 400 | 1rem (16px) | 1.7 |
| 小字 | Inter / Noto Sans SC | 400 | 0.875rem (14px) | 1.5 |
| 极小 | Inter / Noto Sans SC | 400 | 0.75rem (12px) | 1.4 |

CSS 变量控制：
```css
--font-sans: 'Inter', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, sans-serif;
--font-mono: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
```

## 色彩系统

### 浅色模式

```css
--primary: #2563eb;
--primary-light: #60a5fa;
--primary-dark: #1d4ed8;
--accent: #f59e0b;
--accent-light: #fbbf24;
--surface: #ffffff;
--surface-alt: #f8fafc;
--text-primary: #0f172a;
--text-secondary: #475569;
--text-tertiary: #94a3b8;
--border: #e2e8f0;
--border-light: #f1f5f9;
```

### 深色模式

```css
--primary: #60a5fa;
--primary-light: #93c5fd;
--primary-dark: #3b82f6;
--accent: #fbbf24;
--accent-light: #fde68a;
--surface: #0f172a;
--surface-alt: #1e293b;
--text-primary: #f1f5f9;
--text-secondary: #94a3b8;
--text-tertiary: #64748b;
--border: #334155;
--border-light: #1e293b;
```

### 阴影系统

```css
--shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
--shadow-md: 0 4px 6px -1px rgba(0,0,0,0.07), 0 2px 4px -2px rgba(0,0,0,0.05);
--shadow-lg: 0 10px 15px -3px rgba(0,0,0,0.08), 0 4px 6px -4px rgba(0,0,0,0.04);
```

深色模式阴影更暗：
```css
--shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
--shadow-md: 0 4px 6px -1px rgba(0,0,0,0.4);
--shadow-lg: 0 10px 15px -3px rgba(0,0,0,0.4);
```

## 组件设计

### 导航栏
- 毛玻璃效果：`backdrop-filter: blur(16px)` + 半透明背景
- 滚动时阴影加深，底部增加 1px 边框
- 导航链接 hover：背景高亮 + 轻微下移效果
- 搜索框：圆角加大，焦点状态蓝色发光

### 文章卡片
- 保留 Bootstrap `.card` 结构，添加 Tailwind 工具类
- hover 效果：阴影从 sm→md，不下移（去掉 translateY）
- 图片 hover 时保持 scale(1.05) 效果
- AOS 动画：`data-aos="fade-up"`，每张卡片递增 delay

### 侧边栏
- 标题改为左侧 3px 色条装饰（取代底部边框）
- 各部分间距增大（`space-y-6`）
- 标签列表：网格化展示，更紧凑
- 作者区域：增加毛玻璃背景

### 文章内容
- 最大宽度限制（`max-width: 720px`），居中显示
- 代码块：左侧增加 3px 彩色竖条
- 引用块：左侧图标装饰（fas fa-quote-left）
- 图片：淡入加载，圆角
- 目录：sticky 定位，滚动高亮

### 按钮
- 保留渐变色，hover 时阴影变大
- 点击时增加轻微 scale(0.97) 反馈
- 边框按钮增加填充效果

### 评论
- 头像加边框和阴影
- 回复缩进使用左边框装饰
- 评论表单聚焦状态更精致

## 动画与交互

| 位置 | 动画效果 | 触发条件 | 实现方式 |
|------|---------|---------|---------|
| 文章卡片 | fade-up + translateY | 滚动到视口 | AOS |
| 侧边栏部件 | fade-left + translateX | 滚动到视口 | AOS |
| 导航栏 | 阴影/背景 过渡 | 页面滚动 | CSS transition |
| 点赞按钮 | heartbeat | 点击 | Animate.css |
| 收藏按钮 | bounce | 点击 | Animate.css |
| 通知消息 | bounceIn | 触发 | Animate.css |
| 主题切换 | rotate(180deg) | 点击 | CSS transition |
| 卡片 hover | 阴影加深 | hover | CSS transition |
| 分页链接 | scale(1.05) | hover | CSS transition |
| 标签 | translateY(-2px) | hover | CSS transition |
| 图片加载 | fadeIn | 图片加载完成 | CSS animation |

## 深色模式优化

- 渐变过渡动画：`transition: background-color 0.3s ease`
- 代码块背景从纯黑改为深灰
- 行号/分隔线等辅助元素降低对比度
- 图片添加半透明覆盖层降低亮度

## 文件改动清单

### 新增（CDN 链接，无需下载文件）
- Tailwind CSS: `cdn.tailwindcss.com`
- Google Fonts: `fonts.googleapis.com`
- AOS: `unpkg.com/aos@2.3.1`
- Animate.css: `cdnjs.cloudflare.com/ajax/libs/animate.css`

### 修改
- `templates/base.html` — 添加所有 CDN 链接，更新字体
- `static/css/style.css` — 精简化，利用 Tailwind 替代重复代码
- `static/js/main.js` — 添加 AOS 初始化

### 不变
- 所有子模板（只需在需要的地方添加 data-aos 属性）
- Bootstrap 组件样式
- Font Awesome 和 Prism.js

## 实施步骤

1. base.html 中添加 CDN 链接（Tailwind、Google Fonts、AOS、Animate.css）
2. 配置 Tailwind（颜色、字体与 Bootstrap 兼容）
3. 更新 CSS 变量（颜色、字体、阴影）
4. 精简 style.css，用 Tailwind 类替代重复的自定义样式
5. 在 post_list.html 中添加 AOS 动画属性
6. 在 post_detail.html 中添加 AOS 动画属性和阅读体验优化
7. 在 main.js 中初始化 AOS
8. 为点赞/收藏/通知添加 Animate.css 类
9. 优化深色模式过渡和颜色
10. 测试所有页面在浅色/深色模式下的表现

## 未包含在本次优化中的范围

- 不修改 Django 后端代码
- 不修改数据模型和视图逻辑
- 不替换现有的 Bootstrap 组件结构
- 不引入 Node.js 构建流程
