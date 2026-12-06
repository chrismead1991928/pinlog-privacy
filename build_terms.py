#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""渲染 Pin Log 服务条款页（英文主 / 中文副）。

用法：python build_terms.py
输出：terms.html（en，Play 控制台填这个）、terms-zh.html
版式与隐私政策共用，靠 build.py 的 TPL / FONT_STACK 保持同一套视觉。
"""
import io
import os

from build import TPL, FONT_STACK, EMAIL

HERE = os.path.dirname(os.path.abspath(__file__))
UPDATED = "2026-12-06"


def p(v):
    return ("p", v)


def ul(items):
    return ("ul", items)


EN = {
    "file": "terms.html",
    "html_lang": "en",
    "title": "Pin Log — Terms of Service",
    "h1": "Terms of Service",
    "sub": "Pin Log — Site Notes · Last updated %s" % UPDATED,
    "note": (
        "Short version: the app is yours to use, it runs only on your device, the full version is a "
        "one-time purchase handled by Google Play, and you are responsible for your own backups. "
        "The long version is below."
    ),
    "footer": (
        'Questions about these terms: <a href="mailto:__EMAIL__">__EMAIL__</a> · '
        '<a href="./index.html">Privacy Policy</a>'
    ),
    "sections": [
        ("1. Who these terms are between", [
            p("These terms are an agreement between you and the individual developer of Pin Log "
              "(&ldquo;the app&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;). By installing or using the app you accept them. "
              "If you do not accept them, please uninstall the app."),
            p("You must be at least 13 years old to use the app."),
        ]),
        ("2. What the app is", [
            p("Pin Log is an offline note-taking app for site and design work. Notes, photos and project "
              "names you enter are stored in the app&rsquo;s own database on your device. There is no account, "
              "no sign-in, no server, and nothing is uploaded to us."),
            p("Because everything is stored locally, we cannot see, recover or restore your content. If you "
              "lose your device, clear the app&rsquo;s data, or uninstall it, the content is gone unless you made a "
              "backup with the app&rsquo;s own backup feature."),
        ]),
        ("3. Licence", [
            p("We grant you a personal, non-exclusive, non-transferable, revocable licence to use the app on "
              "devices you own or control, for your own purposes, in accordance with these terms and with the "
              "Google Play terms of service."),
            p("You may not: copy, sell, rent, sublicense or redistribute the app; reverse engineer or attempt "
              "to extract its source code except where the law expressly allows it; remove proprietary notices; "
              "or use the app to break any law or to infringe anyone else&rsquo;s rights."),
        ]),
        ("4. Content you create", [
            p("You keep all rights to the notes, photos and other material you put into the app. We claim no "
              "rights over it, and we never receive it."),
            p("You are responsible for making sure you have the right to store the photos you add &mdash; for "
              "example, that your employer or client permits it, and that no site rules or confidentiality "
              "obligations are broken."),
        ]),
        ("5. Free version and one-time purchase", [
            p("The free version covers everyday note taking with one project and a limited number of photos. "
              "A one-time in-app purchase unlocks the full version: unlimited projects, PDF export, the home "
              "screen widget and backup. It is a single payment, not a subscription, and it includes future "
              "updates of the app at no extra cost."),
            p("All payments are processed by Google Play. We never see or store your payment details. Refunds "
              "are handled under Google Play&rsquo;s refund policy; we cannot issue refunds directly. The purchase "
              "is tied to the Google account you bought it with &mdash; keep using that account to keep the full "
              "version."),
        ]),
        ("6. Updates and availability", [
            p("We may release updates, change features, or stop distributing the app. We aim to keep the app "
              "working, but we do not promise that any particular feature will always be available, or that the "
              "app will run on every device or every future version of Android."),
        ]),
        ("7. No warranty", [
            p("The app is provided &ldquo;as is&rdquo; and &ldquo;as available&rdquo;, without warranties of any kind, express or "
              "implied, including fitness for a particular purpose and non-infringement, to the extent permitted "
              "by law."),
            p("In particular: a note, a date or a photo you rely on for a contract, a handover or a dispute is "
              "still your responsibility to check. The app is a memory aid, not a certified record."),
        ]),
        ("8. Limitation of liability", [
            p("To the maximum extent permitted by law, we are not liable for indirect, incidental, special or "
              "consequential damages, nor for lost data, lost profits or business interruption, arising out of "
              "or related to your use of the app."),
            p("Where liability cannot be excluded, our total liability is limited to the amount you actually "
              "paid for the app in the twelve months before the event giving rise to the claim."),
            p("Nothing in these terms limits rights you have under mandatory consumer law in your country of "
              "residence."),
        ]),
        ("9. Ending this agreement", [
            p("You may end it at any time by uninstalling the app. We may end it if you materially breach these "
              "terms. Sections 4, 7, 8 and 10 survive termination."),
        ]),
        ("10. Changes, law and contact", [
            p("We may update these terms when the app changes. The current version is always this page, with "
              "the date at the top; continuing to use the app after an update means you accept the updated terms."),
            p("These terms are governed by the laws of the People&rsquo;s Republic of China, without regard to its "
              "conflict-of-law rules. If a provision is found unenforceable, the rest stays in effect."),
            p('Contact: <a href="mailto:__EMAIL__">__EMAIL__</a>'),
        ]),
    ],
}

ZH = {
    "file": "terms-zh.html",
    "html_lang": "zh-CN",
    "title": "Pin Log — 服务条款",
    "h1": "服务条款",
    "sub": "Pin Log — 现场记录 · 最后更新 %s" % UPDATED,
    "note": (
        "一句话版本：应用归你使用，只跑在你的手机上；完整版是一次性买断、由 Google Play 收款；"
        "备份要靠你自己。完整条款见下。"
    ),
    "footer": (
        '条款相关问题：<a href="mailto:__EMAIL__">__EMAIL__</a> · '
        '<a href="./index.html">隐私政策</a>'
    ),
    "sections": [
        ("1. 适用对象", [
            p("本条款是你与 Pin Log 个人开发者（下称「本应用」「我们」）之间的协议。安装或使用本应用即表示接受本条款；"
              "如不接受，请卸载本应用。"),
            p("使用本应用需年满 13 周岁。"),
        ]),
        ("2. 应用的性质", [
            p("Pin Log 是一款离线的现场记录应用。你输入的笔记、照片与项目名，全部存在你设备上的应用数据库里。"
              "没有账号、没有登录、没有服务器，也不会上传给我们。"),
            p("正因为数据只在本机，我们无法查看、找回或恢复你的内容。设备丢失、清除应用数据或卸载应用后，"
              "内容即消失——除非你使用应用自带的备份功能做过备份。"),
        ]),
        ("3. 授权范围", [
            p("我们授予你一项个人、非独占、不可转让、可撤销的许可：在你拥有或控制的设备上、为你自己的用途使用本应用，"
              "并遵守本条款与 Google Play 服务条款。"),
            p("你不得：复制、出售、出租、转授权或再分发本应用；反向工程或试图提取源代码（法律明确允许的除外）；"
              "移除权利声明；或利用本应用违法、侵害他人权益。"),
        ]),
        ("4. 你创建的内容", [
            p("你在应用内录入的笔记、照片及其他材料的权利全部归你。我们不主张任何权利，也从不接收这些内容。"),
            p("你需自行确认有权保存所添加的照片——例如雇主或客户是否允许，是否违反现场规定或保密义务。"),
        ]),
        ("5. 免费版与一次性购买", [
            p("免费版可日常记录，含 1 个项目与有限张照片。一次性内购解锁完整版：不限项目、PDF 导出、桌面小工具与备份。"
              "一次付费、非订阅，含后续更新，不再另收费。"),
            p("全部款项由 Google Play 处理，我们不接触也不存储你的支付信息。退款按 Google Play 退款政策执行，"
              "我们无法直接退款。购买绑定于下单时的 Google 账号——请继续使用该账号以保留完整版。"),
        ]),
        ("6. 更新与可用性", [
            p("我们可能发布更新、调整功能或停止分发。我们会尽量保证应用可用，但不承诺某个功能永久存在，"
              "也不承诺应用能在所有设备或未来所有 Android 版本上运行。"),
        ]),
        ("7. 不提供担保", [
            p("本应用按「现状」与「现有可用」提供，在法律允许的最大范围内不附带任何明示或默示担保，"
              "包括特定用途适用性与不侵权担保。"),
            p("特别提示：用于合同、交付或争议的一条笔记、一个日期、一张照片，仍需你自行核对。"
              "本应用是记忆辅助工具，不是经认证的记录。"),
        ]),
        ("8. 责任限制", [
            p("在法律允许的最大范围内，我们不对间接、附带、特殊或后果性损害负责，也不对数据丢失、利润损失或"
              "业务中断负责——无论是否因使用本应用引起。"),
            p("在责任无法排除的情形下，我们的全部责任以你在索赔事由发生前十二个月内实际支付的金额为上限。"),
            p("本条款不限制你依所居住国家/地区强制性消费者法律享有的权利。"),
        ]),
        ("9. 协议终止", [
            p("你可随时卸载应用以终止本条款。若你实质违反本条款，我们可终止。第 4、7、8、10 条在终止后继续有效。"),
        ]),
        ("10. 变更、法律适用与联系方式", [
            p("应用变化时我们可能更新本条款。当前版本始终是本页，顶部标注更新日期；更新后继续使用即视为接受。"),
            p("本条款适用中华人民共和国法律（不含冲突法规则）。若某条款被认定不可执行，其余条款仍然有效。"),
            p('联系方式：<a href="mailto:__EMAIL__">__EMAIL__</a>'),
        ]),
    ],
}


def render(page, code):
    sections = []
    for head, blocks in page["sections"]:
        body = []
        for kind, payload in blocks:
            if kind == "p":
                body.append("  <p>%s</p>" % payload)
            elif kind == "ul":
                body.append("  <ul>")
                body.extend("    <li>%s</li>" % it for it in payload)
                body.append("  </ul>")
        sections.append("  <h2>%s</h2>\n%s" % (head, "\n".join(body)))

    # 语言切换只在这两页之间
    other = ZH if code == "en" else EN
    other_label = "中文" if code == "en" else "English"
    langs = '<span class="cur">%s</span> <a href="./%s" hreflang="%s">%s</a>' % (
        "English" if code == "en" else "中文", other["file"], other["html_lang"], other_label)

    return TPL.format(
        html_lang=page["html_lang"],
        title=page["title"],
        font=FONT_STACK.get(code) or FONT_STACK[None],
        langs=langs,
        h1=page["h1"],
        sub=page["sub"],
        note=page["note"],
        sections="\n".join(sections),
        footer=page["footer"],
    ).replace("__EMAIL__", EMAIL)


def main():
    for page, code in ((EN, "en"), (ZH, "zh")):
        html = render(page, code)
        path = os.path.join(HERE, page["file"])
        io.open(path, "w", encoding="utf-8", newline="\n").write(html)
        print("%-14s %6d B" % (page["file"], len(html.encode("utf-8"))))


if __name__ == "__main__":
    main()
