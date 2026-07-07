# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\quand\Documents\个人网站\index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update hero title
html = html.replace(
    '<p class="hero-title">车身部长 / 车身专家</p>',
    '<p class="hero-title">连续创业者 · 车身工程专家 · 投资人</p>'
)

# 2. Update hero description
html = html.replace(
    '20 余年汽车车身设计与开发经验，涵盖从造型可行性分析、结构布置、CAE 优化到量产问题整改的全链条工程实践。',
    '20 余年汽车车身设计与开发经验，连续创业者，区块链一级市场投资人。曾联合创办估值 2 亿的房车科技公司、独立创办汽车工程公司，亦在区块链投资中获得百倍回报。'
)

# 3. Add entrepreneurship section after experience
insert_pos = html.find('<section class="section" id="projects">')
if insert_pos > 0:
    ent = '\n    <!-- ===== Entrepreneurship ===== -->\n'
    ent += '    <section class="section" id="entrepreneurship">\n'
    ent += '        <div class="container">\n'
    ent += '            <div class="section-header">\n'
    ent += '                <span class="section-number">03</span>\n'
    ent += '                <h2 class="section-title">创业经历</h2>\n'
    ent += '                <p class="section-subtitle">Entrepreneurship</p>\n'
    ent += '            </div>\n'
    ent += '            <div class="startup-grid">\n'
    ent += '                <div class="startup-card startup-primary">\n'
    ent += '                    <div class="startup-badge">联合创始人</div>\n'
    ent += '                    <div class="startup-header">\n'
    ent += '                        <h3>霞客乐跨界房车</h3>\n'
    ent += '                        <span class="startup-time">2017 \u2014 至今</span>\n'
    ent += '                    </div>\n'
    ent += '                    <p class="startup-subtitle">湖南霞客乐信息科技有限公司</p>\n'
    ent += '                    <p class="startup-desc">\n'
    ent += '                        以\u201c跨界、简约、绿色、共享\u201d为理念，开发具有房车功能的越野车。作为技术合伙人/研究院院长，主导全铝车身跨界房车研发，拥有发明专利 3 项、外观专利 2 项、实用新型 7 项。公司已完成天使轮融资逾 3000 万元，现估值超 2 亿元。\n'
    ent += '                    </p>\n'
    ent += '                    <div class="startup-metrics">\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">2亿</span>\n'
    ent += '                            <span class="metric-lbl">估值</span>\n'
    ent += '                        </div>\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">3000万</span>\n'
    ent += '                            <span class="metric-lbl">融资金额</span>\n'
    ent += '                        </div>\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">12项</span>\n'
    ent += '                            <span class="metric-lbl">专利</span>\n'
    ent += '                        </div>\n'
    ent += '                    </div>\n'
    ent += '                </div>\n'
    ent += '                <div class="startup-card">\n'
    ent += '                    <div class="startup-badge startup-badge-2">创始人</div>\n'
    ent += '                    <div class="startup-header">\n'
    ent += '                        <h3>长沙驰弗汽车科技</h3>\n'
    ent += '                        <span class="startup-time">2014 \u2014 至今</span>\n'
    ent += '                    </div>\n'
    ent += '                    <p class="startup-subtitle">长沙驰弗汽车科技有限公司</p>\n'
    ent += '                    <p class="startup-desc">\n'
    ent += '                        独立创办的汽车工程公司，团队由奇瑞、江淮、韩国 CES、日本 Tecseed 资深工程师组成。提供整车造型设计、工程开发、SE 工程全流程服务。主要客户包括奇瑞、众泰、蔚来汽车等，参与康迪 K23 EV、蔚来 ES8、众泰 A45 MPV 等多款车型开发。\n'
    ent += '                    </p>\n'
    ent += '                    <div class="startup-metrics">\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">20+</span>\n'
    ent += '                            <span class="metric-lbl">研发项目</span>\n'
    ent += '                        </div>\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">5+</span>\n'
    ent += '                            <span class="metric-lbl">主机厂客户</span>\n'
    ent += '                        </div>\n'
    ent += '                        <div class="metric">\n'
    ent += '                            <span class="metric-val">全流程</span>\n'
    ent += '                            <span class="metric-lbl">整车开发能力</span>\n'
    ent += '                        </div>\n'
    ent += '                    </div>\n'
    ent += '                </div>\n'
    ent += '            </div>\n'
    ent += '        </div>\n'
    ent += '    </section>\n\n'
    html = html[:insert_pos] + ent + html[insert_pos:]

# 4. Update section numbers
replacements = [
    ('<span class="section-number">03</span>\n                <h2 class="section-title">项目经验</h2>',
     '<span class="section-number">04</span>\n                <h2 class="section-title">项目经验</h2>'),
    ('<span class="section-number">04</span>\n                <h2 class="section-title">教育背景</h2>',
     '<span class="section-number">05</span>\n                <h2 class="section-title">教育背景</h2>'),
    ('<span class="section-number">05</span>\n                <h2 class="section-title">荣誉',
     '<span class="section-number">06</span>\n                <h2 class="section-title">荣誉'),
]
for old, new in replacements:
    html = html.replace(old, new)

# 5. Add investment section after honors (but before contact)
contact_pos = html.find('<section class="section section-dark" id="contact">')
if contact_pos > 0:
    inv = '\n    <!-- ===== Investment ===== -->\n'
    inv += '    <section class="section" id="investment">\n'
    inv += '        <div class="container">\n'
    inv += '            <div class="section-header">\n'
    inv += '                <span class="section-number">07</span>\n'
    inv += '                <h2 class="section-title">投资 &amp; 交易</h2>\n'
    inv += '                <p class="section-subtitle">Investment &amp; Trading</p>\n'
    inv += '            </div>\n'
    inv += '            <div class="invest-grid">\n'
    inv += '                <div class="invest-card">\n'
    inv += '                    <div class="invest-icon">\n'
    inv += '                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">\n'
    inv += '                            <line x1="12" y1="1" x2="12" y2="23"/>\n'
    inv += '                            <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>\n'
    inv += '                        </svg>\n'
    inv += '                    </div>\n'
    inv += '                    <h3>区块链一级市场投资</h3>\n'
    inv += '                    <p class="invest-desc">\n'
    inv += '                        深度参与区块链一级市场投资，凭借技术趋势判断力和基本面分析，在多个项目中斩获百倍以上回报，管理资产规模逾千万。\n'
    inv += '                    </p>\n'
    inv += '                    <ul class="invest-highlights">\n'
    inv += '                        <li>多个百倍回报项目</li>\n'
    inv += '                        <li>一级市场早期投资</li>\n'
    inv += '                        <li>千万级资产管理</li>\n'
    inv += '                    </ul>\n'
    inv += '                </div>\n'
    inv += '                <div class="invest-card">\n'
    inv += '                    <div class="invest-icon">\n'
    inv += '                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">\n'
    inv += '                            <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>\n'
    inv += '                        </svg>\n'
    inv += '                    </div>\n'
    inv += '                    <h3>量化交易策略</h3>\n'
    inv += '                    <p class="invest-desc">\n'
    inv += '                        自主研发综合量化交易策略系统（Judgment Condition），融合 Vegas 隧道过滤、谐波形态识别、裸 K 信号确认等多维度技术指标，建立严格的交易纪律和风险管理体系。\n'
    inv += '                    </p>\n'
    inv += '                    <ul class="invest-highlights">\n'
    inv += '                        <li>Vegas 隧道 + MA 趋势判断</li>\n'
    inv += '                        <li>谐波形态 Bat/Gartley/Butterfly/Crab 等</li>\n'
    inv += '                        <li>裸 K 信号确认</li>\n'
    inv += '                        <li>严格交易纪律与风控</li>\n'
    inv += '                    </ul>\n'
    inv += '                </div>\n'
    inv += '            </div>\n'
    inv += '        </div>\n'
    inv += '    </section>\n\n'
    html = html[:contact_pos] + inv + html[contact_pos:]

# 6. Update contact section number
html = html.replace(
    '<span class="section-number">06</span>\n                <h2 class="section-title">联系方式</h2>',
    '<span class="section-number">08</span>\n                <h2 class="section-title">联系方式</h2>'
)

# 7. Update hero stats
html = html.replace(
    'data-target="12">0</span>\n                            <span class="stat-label">+ 量产车型</span>',
    'data-target="20">0</span>\n                            <span class="stat-label">+ 研发项目</span>'
)

html = html.replace(
    'data-target="3">0</span>\n                            <span class="stat-label">项专利/荣誉</span>',
    'data-target="12">0</span>\n                            <span class="stat-label">项专利</span>'
)

html = html.replace(
    'data-target="7">0</span>\n                            <span class="stat-label">家企业任职</span>',
    'data-target="3">0</span>\n                            <span class="stat-label">家公司创办</span>'
)

with open(r'C:\Users\quand\Documents\个人网站\index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('HTML updated successfully!')
