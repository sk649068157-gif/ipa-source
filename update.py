#!/usr/bin/env python3
"""自动更新源：抓 RyukGram 官方源 + YTKACE/NeoFreeBird 官方 GitHub 最新版，合并成 apps.json。
显示文案中文化：已知版本用内嵌中文更新日志；未知新版本保留官方英文原文并加中文提示，
避免每 6 小时自动更新把中文冲掉。不依赖任何翻译 API、不含密钥。"""
import json, re, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req))

# ---- 中文文案 ----
RYUK_LOCALIZED = (
    "RyukGram 是 iOS 版 Instagram 增强客户端：完整 Instagram 功能，内置隐私、记录与自定义增强。"
    "主要功能：关注请求追踪、已读回执、快拍观众洞察、已删除消息记录、设备 ID 伪装、媒体下载、"
    "自定义聊天主题、可自定义标签栏。全部在设备本地运行。下载链接直达官方项目文件，不重新打包。"
)

RYUK_CN = {
    "v2.2.0": """【中文版】RyukGram v2.2.0 更新内容（基于 Instagram 460.0.0）

🆕 新功能
界面与主题：
- 观看历史、点赞、评论、导出的聊天等可设为标签页、主页快捷方式或长按标签打开
- 「已保存」里可切换查看已保存、已点赞、已观看的帖子，同一页搞定
- 新增泰语翻译

通知：
- 防刷屏（原「垃圾消息保护」）：连发消息只提醒一次并合并为一条通知；语音和阅后即焚连发也会合并
- 字体下载、相册导入/编辑、转发也可以取消了
- 任务显示完成进度，如 12/40

设置与快捷方式：
- 安装检查会指出安装的真实问题和修复方法，安装后显示一次
- 安装检查会提示哪种构建更适合你的证书
- 当前安装无法运行的设置会变灰并说明原因

动态与过滤：
- 评论可按粉丝数排序
- 「不推荐用户」可按位置分别设置
- 屏蔽 Instagram 提示时，也会挡住「更新你的 iPhone」这类全屏弹窗

Reels 与播放器：
- 可关闭「按住加速」，按住 Reels 边缘不再 2 倍速播放

快拍与 Instants：
- 快拍偷看可选择在哪些界面生效
- 可把任何快拍加到自己的快拍，不受对方关闭转发限制
- 最高上传画质：快拍和帖子图片压缩大幅减少
- 全画质 Instants 可发给自定义名单，不限密友

消息：
- 长按聊天可滚动预览，不标记已读
- 未发送消息指示器：图标标签、可选圆圈、删除线，设置里可实时预览
- 聊天导出无消息数量限制，可直接跳到指定日期，重启后可继续
- 「按住发送」支持在「总是显示/从不显示」中加入群聊
- 分享面板和搜索结果里可置顶联系人

主页与用户：
- 清理动态：浏览观看历史、点赞、评论、转发等，逐项或全部删除
- 从相册、帖子搜索、已删除消息或粘贴链接打开的帖子，返回时回到原处
- 伪装的粉丝数等可显示为文字，如「少数」，关注者/正在关注标签也会显示
- 可隐藏自己主页的专业版数据面板

相册与编辑：
- 文件名可自选包含内容，或用占位符自定义格式
- 多人内容一起保存时，每人一个相册文件夹，每文件保留原名
- 从「完成」按钮即可制作 GIF

高级与功能开关：
- 功能实验室预设：居中聊天标题、备忘录效果；经典导航恢复旧版主页标题
- 预设和 Meta 眼镜模式无需先开功能实验室即可用
- Instagram 460 的每个 MobileConfig 配置和字段都有名称，新项有标记

🛠 修复
Instagram 兼容：
- 适配 Instagram 460
- 左滑看主页、显示 Reels 日期、Reels 限额、关注动态恢复正常
- 自定义贴纸颜色、隐藏搜索建议/备忘录栏/推荐帖子标签恢复正常
- 原生标签栏在 iOS 26 上正常，不再循环闪退
- 设备伪装覆盖所有连接和网页，使用 Instagram 登录可接受的 iOS 版本
- iOS 15：上传帖子/快拍不再循环闪退；第二天起打开不再很快闪退；修复多处 iOS 16 才有的功能调用
- 移除「按住 2 倍速」预设

消息：
- 取消发送所选消息始终可用，Instagram 不再显示删除弹窗时也行
- 只为自己删除的消息不再被标记或提示为已取消发送
- 静音来电不再导致 iOS 关闭 Instagram
- 收件箱长按锁定聊天不再显示预览
- 从预览打开聊天后返回收件箱，不再回主页
- 隐藏 Blend 和隐藏标签也会从聊天标题的「…」菜单中移除，菜单为空时隐藏
- 聊天标题按钮不再压住长名字
- 相册编辑的聊天图片可再次发送
- 「按住发送」按你设定的「总是显示」顺序排列联系人
- 分享面板置顶联系人保持网格整齐
- 聊天导出包含快拍回复文字
- PDF 导出可处理超长聊天
- 长按未发送消息时删除线保持
- 聊天主题气泡在分组时填满圆角
- 链接 GIF 保持原比例，不再裁成方形
- 从长按菜单下载语音消息不再残留表情反应栏

快拍与 Instants：
- 修复自定义字体时点快拍文字工具闪退，字体出问题时下次启动自动关闭该字体
- 修复打开 Instants、观看已看快拍闪退
- 快拍偷看在每个有快拍圈的头像上立即出现，点开即看
- 无快拍用户不再出现偷看，其菜单的静音可用
- 有确认弹窗时快拍等待，不会误点赞或回复
- 自定义快拍背景色在转发帖子上显示
- 伪装的快拍观看数也显示在观众列表标题
- 快拍观众列表跟随主题，刷新按钮图标恢复
- 快拍回复框不再套用聊天主题颜色
- Instants 按钮在新版 Instants 标题中重新显示
- 全画质 Instants 通过 Instagram 自己的连接上传
- 标记 Instants 已看立即送达对方，关闭查看器也有效
- 已保存的 Instants 保留正确用户名、日期和文件名，可全部保存

主页与过滤：
- 切换带独立设置档案的账号即时生效
- 刚发出的关注请求被拒绝时立即显示为已拒绝，卡住的检查自动恢复
- 真实粉丝不再短暂显示「未关注你」，主页追踪器也不再显示已取关
- 批量操作切换账号时停止，未执行的不会用到新账号上
- 主页浏览量和「关注你」不再重叠

界面与稳定性：
- 修复侧载安装共享文件夹不可写时的登录闪退
- 关闭视频自动播放不再让动态闪退
- 修复查看帖子详情和部分帖子闪退
- 修复搜索、音乐搜索、Reels 菜单和主页网格的偶发闪退
- 导入大量功能实验室改动不再卡死应用
- 按住 Reels 时若设为播放控件，打开播放面板
- 拒绝确认刷新不再让转圈一直转
- 只有下载用进度气泡，其他任务用提示条显示进度
- 导入大量文件到相册不再阻塞应用
- 相册排序和筛选面板滑动顺畅
- 多个自定义标签时高亮当前标签，不再高亮第一个
- 主页快捷按钮不再遮挡「关注」和「为你推荐」标签
- 冷启动后动态顶部不再留空条
- 越狱设备上两个 RyukGram 不再同时运行，安装检查会提示

⚠️ 已知问题
- 地区限制的歌曲在 Instagram 提供无音频视频时可能仍无声
- Instagram 446 及以后版本，取消关注确认在主页上缺失""",
}

UNKNOWN_PREFIX = "【中文提示】这是新版本，中文更新日志暂未翻译，以下为官方英文原文：\n\n"

def ryuk_cn_text(app):
    """已知版本返回中文，未知返回 None"""
    desc = app.get("versionDescription", "") or ""
    subtitle = app.get("subtitle", "") or ""
    for key, text in RYUK_CN.items():
        if key in desc or key in subtitle:
            return text
    if app.get("version") in RYUK_CN:
        return RYUK_CN[app["version"]]
    return None

def localize_ryuk(app):
    app = dict(app)
    app["localizedDescription"] = RYUK_LOCALIZED
    m = re.search(r"RyukGram\s+v[\d.]+", app.get("subtitle", "") or "")
    ver = m.group(0) if m else app.get("version", "")
    app["subtitle"] = f"Instagram 增强版 · RyukGram{(' ' + ver.split()[-1]) if ver else ''}"
    cn = ryuk_cn_text(app)
    if cn:
        app["versionDescription"] = cn
    elif app.get("versionDescription") and not app["versionDescription"].startswith("【中文"):
        app["versionDescription"] = UNKNOWN_PREFIX + app["versionDescription"]
    # versions 数组：当前版本同步中文，旧版本加中文提示保留英文
    versions = []
    for v in app.get("versions", []) or []:
        v = dict(v)
        if v.get("version") == app.get("version") and cn:
            v["localizedDescription"] = cn
        elif v.get("localizedDescription") and not v["localizedDescription"].startswith("【中文"):
            v["localizedDescription"] = UNKNOWN_PREFIX + v["localizedDescription"]
        versions.append(v)
    if versions:
        app["versions"] = versions
    return app

def add_versions(app):
    """补 AltStore 新格式 versions 数组，兼容万能签等客户端"""
    if not app.get("versions"):
        app["versions"] = [{
            "version": app["version"],
            "date": app.get("versionDate", ""),
            "downloadURL": app["downloadURL"],
            "size": app.get("size", 0),
            "localizedDescription": app.get("versionDescription", ""),
            "minOSVersion": app.get("minOSVersion", ""),
        }]
    return app

ryuk = get("https://source.ryuksign.com/plugins")
rel = get("https://api.github.com/repos/itzzace/ytkace/releases/latest")
ipa = [a for a in rel["assets"] if a["name"].endswith(".ipa") and "iOS16" not in a["name"]][0]
yt_version = ipa["name"].split("_YouTube_")[1].replace(".ipa", "")

yt = {
    "name": "YTKACE",
    "bundleIdentifier": "com.google.ios.youtube",
    "developerName": "itzzace",
    "subtitle": "YouTube 增强版 · SponsorBlock/后台播放/下载",
    "localizedDescription": "YTKACE 是免费开源的 iOS YouTube 增强版，支持 SponsorBlock 跳过赞助片段、后台播放、下载等。IPA 下载链接直达官方 GitHub 发布（itzzace/ytkace），不重新打包。需要 iOS 17 或更高版本。",
    "iconURL": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/01/77/e7/0177e7c3-4911-c8e3-3a9f-c3b4c25ccad0/logo_youtube_2024_q4_color-0-0-1x_U007emarketing-0-0-0-7-0-0-0-85-220.png/512x512bb.jpg",
    "category": "entertainment",
    "version": yt_version,
    "versionDate": rel["published_at"],
    "versionDescription": f"【中文版】YTKACE {rel['tag_name']}，基于 YouTube {yt_version}。官方发布页：{rel['html_url']}",
    "downloadURL": ipa["browser_download_url"],
    "size": ipa["size"],
    "minOSVersion": "17.0",
    "appPermissions": {"entitlements": [], "privacy": {}},
}

rel_ytm = get("https://api.github.com/repos/itzzace/ytmace/releases/latest")
ipa_ytm = [a for a in rel_ytm["assets"] if a["name"].endswith(".ipa") and "iOS16" not in a["name"]][0]
ytm_version = ipa_ytm["name"].split("_YouTubeMusic_")[1].replace(".ipa", "")

ytm = {
    "name": "YTMACE",
    "bundleIdentifier": "com.google.ios.youtubemusic",
    "developerName": "itzzace",
    "subtitle": "YouTube Music 增强版 · 后台播放/无广告/下载",
    "localizedDescription": "YTMACE 是免费开源的 iOS YouTube Music 增强版（YTKACE 同作者），支持后台播放、无广告、下载、SponsorBlock 等。IPA 下载链接直达官方 GitHub 发布（itzzace/ytmace），不重新打包。需要 iOS 17 或更高版本。",
    "iconURL": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/94/06/7f/94067f8a-66ba-d58a-607b-9a7deb1e5532/logo_youtube_music_2024_q4_color-0-0-1x_U007emarketing-0-0-0-7-0-0-0-85-220.png/512x512bb.jpg",
    "category": "entertainment",
    "version": ytm_version,
    "versionDate": rel_ytm["published_at"],
    "versionDescription": f"【中文版】YTMACE {rel_ytm['tag_name']}，基于 YouTube Music {ytm_version}。官方发布页：{rel_ytm['html_url']}",
    "downloadURL": ipa_ytm["browser_download_url"],
    "size": ipa_ytm["size"],
    "minOSVersion": "17.0",
    "appPermissions": {"entitlements": [], "privacy": {}},
}

rel2 = get("https://api.github.com/repos/NeoFreeBird/app/releases/latest")
ipa2 = [a for a in rel2["assets"] if a["name"].endswith(".ipa") and "sideloaded-X" in a["name"]][0]
nfb_version = ipa2["name"].rsplit("_", 1)[1].replace(".ipa", "")
nfb = {
    "name": "NeoFreeBird",
    "bundleIdentifier": "com.atebits.Tweetie2",
    "developerName": "NeoFreeBird",
    "subtitle": "X/Twitter 增强版 · 去广告/下载/自定义",
    "localizedDescription": "NeoFreeBird 是 iOS 版 X/Twitter 增强客户端，支持去广告、下载、自定义等。IPA 下载链接直达官方 GitHub 发布（NeoFreeBird/app）侧载版 X，不重新打包。",
    "iconURL": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/e4/8f/2f/e48f2fcc-d17c-0f27-1cb0-dec11d4cf809/ProductionAppIcon-0-0-1x_U007emarketing-0-8-0-85-220.png/512x512bb.jpg",
    "category": "social",
    "version": nfb_version,
    "versionDate": rel2["published_at"],
    "versionDescription": f"【中文版】NeoFreeBird {rel2['tag_name']}，基于 X {nfb_version}。官方发布页：{rel2['html_url']}",
    "downloadURL": ipa2["browser_download_url"],
    "size": ipa2["size"],
    "minOSVersion": "15.0",
    "appPermissions": {"entitlements": [], "privacy": {}},
}

# EeveeSpotify：维护方 SideloadLabs 自己的 AltStore 源，取 PATCHED 版（付费证书/巨魔用）
eevee_src = get("https://raw.githubusercontent.com/SideloadLabs/SideloasLabs-AltSource/refs/heads/main/apps.json")
eevee_raw = [a for a in eevee_src["apps"] if "PATCHED" in a["name"]][0]

def real_size(url, fallback):
    """维护方源里 size 写的是占位数字，用 Range 请求拿真实大小，失败保留已知值"""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            cr = r.headers.get("Content-Range", "")
            if "/" in cr:
                return int(cr.rsplit("/", 1)[1])
    except Exception:
        pass
    return fallback

eevee = {
    "name": "EeveeSpotify",
    "bundleIdentifier": eevee_raw["bundleIdentifier"],
    "developerName": "SideloadLabs",
    "subtitle": "Spotify 增强版 · 无广告/免费听（付费证书版）",
    "localizedDescription": "EeveeSpotify 是 iOS 版 Spotify 增强客户端：让 Spotify 以为你有 Premium，无广告免费听，另有自定义歌词等功能。这是 PATCHED 版，适用于付费证书签名。IPA 下载链接直达维护方 SideloadLabs 官方源文件，不重新打包。注意：不能下载歌曲离线听。",
    "iconURL": eevee_raw.get("iconURL", ""),
    "category": "entertainment",
    "version": eevee_raw["version"],
    "versionDate": eevee_raw.get("versionDate", ""),
    "versionDescription": f"【中文版】EeveeSpotify 基于 Spotify {eevee_raw['version']}（PATCHED 版，付费证书用）。官方项目：https://github.com/SideloadLabs/EeveeSpotifyReincarnated",
    "downloadURL": eevee_raw["downloadURL"],
    "size": real_size(eevee_raw["downloadURL"], 143399928),
    "minOSVersion": "15.0",
    "tintColor": "1DB954",
    "appPermissions": {"entitlements": [], "privacy": {}},
}

source = {
    "name": "孙先生的软件源",
    "identifier": "com.sun.source",
    "subtitle": "RyukGram + YTKACE + YTMACE + NeoFreeBird + EeveeSpotify，下载链接直达官方项目",
    "description": "个人自建源：RyukGram、YTKACE、YTMACE、NeoFreeBird、EeveeSpotify。所有 IPA 下载链接均指向官方项目文件，不重新打包。",
    "iconURL": ryuk["apps"][0].get("iconURL", ""),
    "tintColor": "0A84FF",
    "apps": [add_versions(localize_ryuk(ryuk["apps"][0])), add_versions(yt), add_versions(ytm), add_versions(nfb), add_versions(eevee)],
    "news": [],
}
json.dump(source, open("apps.json", "w"), ensure_ascii=False, indent=2)
print("updated:", [a["name"] + " " + a["version"] for a in source["apps"]])
