# Django 个人博客系统

基于 Django 5.2 的企业级个人博客系统，采用 MySQL 数据库与 Bootstrap 5 前端。完整实现了博客内容管理、用户社交互动、性能优化与现代化后台管理等功能模块。

## 技术栈

| 层 | 技术 |
|---|------|
| 后端框架 | Django 5.2.3 |
| 数据库 | MySQL 8.0（utf8mb4） |
| 前端 | Bootstrap 5、Font Awesome、Prism.js |
| 富文本编辑 | CKEditor 6.7 |
| 标签系统 | django-taggit 6.1 |
| 部署方案 | gunicorn + nginx（子路径转发） |

## 核心功能

### 前台
- **文章系统**：列表分页、特色推荐、详情展示（代码高亮、自动目录、阅读进度追踪）
- **内容分类**：分类浏览、标签云、全文搜索、年月归档
- **社交互动**：评论（嵌套回复）、点赞、收藏、关注、实时通知
- **用户体验**：明暗主题切换、响应式设计、多级评论

### 后台（自定义 Admin）
- **内容管理**：文章/分类/标签/评论的 CRUD 操作
- **用户管理**：用户资料、权限控制、社交关系管理
- **系统管理**：网站全局设置（SEO、分析代码）、访客日志、阅读进度统计
- **性能优化**：列表页预加载外键（`list_select_related`）、大数据量翻页优化

## 数据模型

```
Post / Category / Tag         — 核心内容
Comment / PostLike / PostFavorite / UserFollow / CommentLike — 社交互动
Notification / ReadingProgress / VisitorLog — 辅助功能
UserProfile / SiteSettings    — 系统配置
```

## 项目亮点

### 架构设计
- **模块化模型设计**：13 个数据模型覆盖内容管理、社交互动、辅助功能三层，关系清晰
- **混合视图架构**：CBV + FBV 配合，CBV 负责列表/详情页，FBV 处理 AJAX 交互请求
- **全局上下文注入**：通过自定义 context processor 统一注入导航分类和博主信息，消除视图重复代码

### 性能优化
- **数据库查询优化**：全面使用 `select_related` / `prefetch_related` 预加载外键关联，消除 N+1 查询
- **数据库端分组**：归档页面使用 `TruncMonth` 数据库端分组，避免 Python 循环聚合
- **Admin 优化**：后台列表页配置 `list_select_related` 和 `show_full_result_count`，提升大数据量下的翻页性能
- **索引设计**：为 `published_at`、`status`、`is_featured` 等高频查询字段添加数据库索引

### 用户体验
- **暗色模式默认**：开发者友好的暗色主题首次访问默认启用，支持本地持久化切换
- **自定义 Admin 界面**：覆盖 Django Admin 默认模板，统一字体与配色，优化登录页、列表页、表单控件样式
- **AJAX 无刷新交互**：点赞、收藏、关注、通知已读等操作通过 AJAX 异步完成，无需页面刷新

### 代码质量
- **信号合并**：User 的 post_save 信号从两个接收器合并为一个，消除逻辑冗余
- **上下文处理器统一管理**：将分散在 3 个视图中的 User.objects.first() 逻辑抽取为公共工具函数
- **导入规范**：清理重复导入、未使用导入，`import re` 从方法内移至模块顶层

### 部署能力
- **子路径部署**：支持 nginx 子路径转发（`domain.com/blog/`），可与个人展示站共用域名
- **标准 Django 结构**：项目结构清晰，迁移、静态文件收集、环境配置标准化
- **依赖精简**：仅保留 7 个必要依赖包，移除间接依赖

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 数据库配置（MySQL）
# 修改 personal_blog/settings.py 中的 DATABASES 配置

# 初始化
python manage.py migrate
python manage.py init_data    # 创建管理员和示例数据

# 启动
python manage.py runserver
```

默认管理员：`admin` / `admin123`

## 部署示例（nginx 子路径）

```nginx
# domain.com → 个人展示页（静态文件）
# domain.com/blog/ → Django 博客

location / {
    root /var/www/portfolio;
    try_files $uri $uri/ =404;
}

location /blog/ {
    proxy_pass http://127.0.0.1:8000/;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

部署前取消注释 `settings.py` 中 `FORCE_SCRIPT_NAME = '/blog'`，并执行 `collectstatic`。

## 项目结构

```
django_blog/
├── blog/                   # 核心应用
│   ├── models.py           # 13 个数据模型
│   ├── views.py            # 3 个类视图 + 15 个函数视图
│   ├── admin.py            # 自定义 Admin 配置（含性能优化）
│   ├── middleware.py       # 访客日志中间件
│   ├── utils.py            # 公共工具函数
│   ├── signals.py          # 用户资料自动创建信号
│   └── templatetags/       # 自定义模板标签
├── templates/
│   ├── base.html           # 基础骨架（暗色模式、导航、页脚）
│   ├── admin/              # 自定义 Admin 界面模板
│   └── blog/               # 10 个页面模板
├── static/                 # CSS / JS / 字体文件
├── LICENSE                 # GPL-3.0
└── personal_blog/          # Django 项目配置
    └── settings.py         # 全局配置
```

## 许可证

本项目采用 [GNU General Public License v3.0](LICENSE) 开源。
