"""
导入近期计算机领域热门文章到博客
涵盖：OpenCLAW(小龙虾)、DeepSeek、Manus AI、AI Agent、Zero-Token 等热门话题
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from blog.models import Category, Post
from datetime import timedelta
import random


class Command(BaseCommand):
    help = '导入近期计算机领域热门文章'

    def handle(self, *args, **options):
        # 获取管理员用户
        admin_user = User.objects.filter(is_superuser=True).first()
        if not admin_user:
            self.stdout.write(self.style.ERROR('-[FAIL] 未找到管理员用户，请先运行 init_data'))
            return

        # 创建或获取 AI 分类
        ai_category, created = Category.objects.get_or_create(
            slug='artificial-intelligence',
            defaults={
                'name': '人工智能',
                'description': 'AI、大模型、智能体等人工智能相关文章',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('-[OK] 分类 "人工智能" 创建成功'))

        # 创建或获取 开发工具 分类
        tools_category, created = Category.objects.get_or_create(
            slug='dev-tools',
            defaults={
                'name': '开发工具',
                'description': '开发者工具、开源项目、效率工具等',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('-[OK] 分类 "开发工具" 创建成功'))

        # 文章数据 —— 发布日期合理分布在近两个月内
        today = timezone.now().date()
        articles = [
            {
                'title': 'OpenCLAW（小龙虾）—— 开源个人 AI 助手的崛起',
                'slug': 'openclaw-xiaolongxia-ai-assistant',
                'excerpt': 'OpenCLAW 是 2025 年增长最快的开源项目，以惊人的 38 万+ Star 成为 GitHub 历史上最火爆的仓库。这款被中国开发者亲切称为"小龙虾"的个人 AI 助手，正彻底改变我们与 AI 的交互方式。',
                'content': '''
                <h2>什么是 OpenCLAW？</h2>
                <p>OpenCLAW 是一款开源的个人 AI 助手，由 Peter Steinberger 创建，可以 24/7 运行在你的个人电脑上。它支持 Mac、Windows 和 Linux 三大平台，通过 29+ 种聊天渠道提供服务，包括 WhatsApp、Telegram、Discord、Slack、Signal、iMessage、微信和 QQ 等。</p>

                <p>在中国开发者社区中，OpenCLAW 被亲切地称为"小龙虾"——这个昵称直接来自其龙虾吉祥物和品牌形象。</p>

                <h2>为什么 OpenCLAW 如此火爆？</h2>
                <p>OpenCLAW 的核心理念是让 AI 真正成为你的个人助手，而不是一个需要手动操作的网页工具：</p>
                <ul>
                    <li><strong>持久记忆</strong>：OpenCLAW 拥有长期记忆能力，它能记住你的偏好、习惯和历史对话</li>
                    <li><strong>多平台接入</strong>：无论你用哪个聊天软件，都可以与你的小龙虾助手对话</li>
                    <li><strong>系统控制能力</strong>：它可以浏览网页、控制系统、运行 Shell 命令</li>
                    <li><strong>社区技能生态</strong>：5,400+ 社区技能，从代码审查到自动化运营，无所不包</li>
                </ul>

                <h2>中国社区的火热反响</h2>
                <p>中国开发者是 OpenCLAW 最大的用户群体之一。社区涌现了大量中文教程和资源：</p>
                <ul>
                    <li>openclaw101（2.9k Stars）—— 7 天中文教程</li>
                    <li>openclaw-zero-token（5.1k Stars）—— 零 Token 使用各大模型</li>
                    <li>awesome-openclaw-skills（51.2k Stars）—— 社区技能合集</li>
                </ul>

                <h2>企业层面的认可</h2>
                <p>OpenCLAW 的影响力已经超越了开源社区：微软在 Build 2025 大会上展示了受 OpenCLAW 启发的 "Scout" 项目；Nvidia 也与 OpenCLAW 合作推出了技能安全框架。</p>

                <p>可以说，OpenCLAW 重新定义了个人 AI 助手的标准，让每个人都拥有一个随时在线的"小龙虾"成为可能。</p>
                ''',
                'category': ai_category,
                'tags': ['OpenCLAW', 'AI', '开源', '人工智能', '小龙虾'],
                'is_featured': True,
                'published_at': today - timedelta(days=3),
                'views': random.randint(500, 1500),
            },
            {
                'title': 'DeepSeek 梁文锋：从量化交易到 AI 新贵的传奇之路',
                'slug': 'deepseek-liangwenfeng-ai-journey',
                'excerpt': 'DeepSeek 创始人梁文锋登顶 AI 领域新首富，他的故事是中国 AI 创业者的缩影。从量化交易到千亿参数大模型，DeepSeek 正在重塑全球 AI 格局。',
                'content': '''
                <h2>梁文锋的传奇转身</h2>
                <p>从量化交易到 AI 大模型，梁文锋的创业故事堪称中国科技界的传奇。2025 年，随着 DeepSeek 估值持续攀升，这位低调的创始人登上了"AI 新首富"的宝座。</p>

                <h2>DeepSeek 的技术突破</h2>
                <p>DeepSeek 之所以能在激烈的大模型竞争中脱颖而出，依赖的是多项核心技术突破：</p>
                <ul>
                    <li><strong>MoE 架构优化</strong>：混合专家模型架构大幅降低了推理成本</li>
                    <li><strong>长上下文窗口</strong>：率先支持超长文本处理</li>
                    <li><strong>开源策略</strong>：坚持开源，赢得了全球开发者的口碑</li>
                </ul>

                <h2>生态影响力</h2>
                <p>DeepSeek 已经深深融入了全球开源 AI 生态。在 OpenCLAW 的 zero-token 模式下，DeepSeek 是首批被支持的模型之一，与 Qwen、Kimi、Claude、ChatGPT 等顶级模型并列。</p>

                <p>更重要的是，DeepSeek 证明了：中国 AI 团队完全有能力在基础大模型领域与世界顶尖水平抗衡，同时也为全球 AI 社区提供了高性价比的模型选择。</p>
                ''',
                'category': ai_category,
                'tags': ['DeepSeek', '梁文锋', '大模型', 'AI', '人工智能'],
                'is_featured': True,
                'published_at': today - timedelta(days=10),
                'views': random.randint(300, 800),
            },
            {
                'title': '腾讯 135 亿收购 Manus AI：中国 AI 军备竞赛白热化',
                'slug': 'tencent-acquires-manus-ai',
                'excerpt': '腾讯牵头以约 135 亿元人民币收购 Manus AI，这是中国互联网巨头在 AI 领域最大手笔的收购之一。这笔交易标志着中国 AI 产业整合进入新阶段。',
                'content': '''
                <h2>巨额收购背后的战略布局</h2>
                <p>2025 年，腾讯以惊人的 135 亿人民币收购了 AI 初创公司 Manus AI。这笔交易不仅金额巨大，更反映了中国互联网巨头在 AI 领域的抢滩布局已进入白热化阶段。</p>

                <h2>Manus AI 的技术价值</h2>
                <p>Manus AI 在 AI Agent 领域拥有多项核心技术：</p>
                <ul>
                    <li><strong>多智能体协作框架</strong>：支持复杂任务的分解与多 Agent 协同</li>
                    <li><strong>企业级 AI 自动化</strong>：在金融、电商等行业有成熟的落地案例</li>
                    <li><strong>先进的工具调用能力</strong>：让 AI Agent 能够自主使用各类 API 和工具</li>
                </ul>

                <h2>腾讯的 AI 拼图</h2>
                <p>收购 Manus AI 是腾讯 AI 战略的重要一环。近年来，腾讯在 AI 领域持续加大投入，从混元大模型到各类 AI 应用，再到此次收购，腾讯正在构建完整的 AI 生态链。</p>

                <p>这笔交易也引发了业内对 AI 人才和技术的争夺讨论。随着 AI 创业公司的估值水涨船高，大厂的"扫货"行为可能会进一步加速行业整合。</p>
                ''',
                'category': ai_category,
                'tags': ['腾讯', 'Manus AI', '收购', 'AI', '人工智能'],
                'is_featured': False,
                'published_at': today - timedelta(days=18),
                'views': random.randint(200, 600),
            },
            {
                'title': 'Zero-Token AI：不花一分钱调用顶级大模型',
                'slug': 'zero-token-ai-no-api-key',
                'excerpt': 'OpenCLAW 生态中诞生的 zero-token 技术彻底颠覆了 AI 使用方式——无需任何 API Key，就能使用 DeepSeek、ChatGPT、Claude 等顶级模型。这是怎么做到的？',
                'content': '''
                <h2>Zero-Token 的革命性突破</h2>
                <p>在 OpenCLAW 社区中，一个名为 openclaw-zero-token 的项目获得了 5,100+ Star，它的核心理念令人震惊：不花一分钱 API 费用，就能调用几乎所有主流 AI 大模型。</p>

                <h2>实现原理</h2>
                <p>Zero-Token 技术的工作原理是通过 Web Auth 方式认证，绕过了传统的 API Key 计费模式：</p>
                <ul>
                    <li><strong>Web 认证</strong>：利用模型提供商网页端的认证机制</li>
                    <li><strong>多模型支持</strong>：DeepSeek、Qwen、Kimi、Claude、ChatGPT、Gemini、Grok、Doubao 全支持</li>
                    <li><strong>本地代理</strong>：在本地运行代理服务，将聊天接口转换为标准 API</li>
                </ul>

                <h2>对开发者意味着什么</h2>
                <p>这项技术对个人开发者和创业者来说意义重大：</p>
                <ul>
                    <li><strong>零成本实验</strong>：不需要充值就能尝试不同的 AI 模型</li>
                    <li><strong>模型对比</strong>：可以轻松并排对比不同模型的输出质量</li>
                    <li><strong>快速原型</strong>：加速 AI 应用的开发迭代速度</li>
                </ul>

                <p>当然，zero-token 方式更多用于开发和实验环境。生产环境仍建议使用官方 API 以获得更好的稳定性、速度和 SLA 保障。</p>
                ''',
                'category': tools_category,
                'tags': ['Zero-Token', 'AI', '开源', 'OpenCLAW', 'API'],
                'is_featured': False,
                'published_at': today - timedelta(days=25),
                'views': random.randint(400, 1000),
            },
            {
                'title': '2025 年 AI Agent 生态大爆发：从个人助手到企业自动化',
                'slug': 'ai-agent-ecosystem-2025',
                'excerpt': '2025 年是 AI Agent 的元年。从 OpenCLAW 的 38 万 Star 到各大科技巨头的 Agent 平台，AI Agent 正在从概念走向全面落地。本文将深入分析 AI Agent 生态的最新进展。',
                'content': '''
                <h2>AI Agent 为何在 2025 年爆发</h2>
                <p>如果说 2023-2024 年是大语言模型的基础建设期，那么 2025 年就是 AI Agent 的应用爆发期。推动这一轮爆发的核心因素有三：</p>

                <h3>1. 模型能力的质变</h3>
                <p>以 Claude、GPT、DeepSeek 为代表的模型在工具调用、长上下文理解和多步推理上取得了质的飞跃，让 Agent 能够胜任更复杂的任务。</p>

                <h3>2. 开源社区的推动</h3>
                <p>OpenCLAW 以 38 万+ Star 证明了开源 Agent 框架的巨大需求。其 5,400+ 社区技能覆盖了从代码审查、自动化运营到个人助理的方方面面。</p>

                <h3>3. 企业级应用的成熟</h3>
                <p>多智能体协作框架（如 OpenCLAW-Mission-Control）使得企业可以编排多个 AI Agent 协同工作，完成复杂的业务流程自动化。</p>

                <h2>AI Agent 的主要应用场景</h2>
                <ul>
                    <li><strong>个人助理</strong>：24/7 在线的个人 AI，管理日程、邮件、消息</li>
                    <li><strong>代码开发</strong>：自动代码审查、Bug 修复、重构建议</li>
                    <li><strong>数据分析</strong>：自主探索数据、生成报告、发现洞察</li>
                    <li><strong>运维自动化</strong>：监控告警、故障排查、自动修复</li>
                    <li><strong>金融交易</strong>：AI 驱动的量化策略和风险管理</li>
                </ul>

                <h2>未来展望</h2>
                <p>随着多模态能力的增强和推理成本的持续下降，AI Agent 将在更多领域替代传统软件。未来的软件架构将不再是"用户操作界面"，而是"AI Agent 协作网络"。</p>
                ''',
                'category': ai_category,
                'tags': ['AI Agent', '人工智能', '自动化', 'OpenCLAW', '大模型'],
                'is_featured': True,
                'published_at': today - timedelta(days=35),
                'views': random.randint(350, 900),
            },
        ]

        created_count = 0
        for article in articles:
            post, created = Post.objects.get_or_create(
                slug=article['slug'],
                defaults={
                    'title': article['title'],
                    'content': article['content'],
                    'excerpt': article['excerpt'],
                    'author': admin_user,
                    'category': article['category'],
                    'status': 'published',
                    'is_featured': article['is_featured'],
                    'published_at': article['published_at'],
                    'views': article['views'],
                }
            )

            if created:
                post.tags.add(*article['tags'])
                created_count += 1
                self.stdout.write('  [OK] "{title}" -> {date}'.format(
                    title=post.title, date=article['published_at']))

        self.stdout.write(self.style.SUCCESS(
            '\n[SUCCESS] 成功导入 {count} 篇热门文章！'.format(count=created_count)))
        if created_count > 0:
            self.stdout.write('文章日期分布：')
            for a in articles:
                self.stdout.write('  {date} -- {title}'.format(
                    date=a['published_at'], title=a['title']))
