#!/usr/bin/env python3
"""自动更新源：抓 RyukGram 官方源 + YTKACE 官方 GitHub 最新版，合并成 apps.json"""
import json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req))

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
    "localizedDescription": "YTKACE is a free, open-source YouTube enhancer for iOS. IPA links directly to the official GitHub release (itzzace/ytkace). Requires iOS 17+.",
    "iconURL": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/01/77/e7/0177e7c3-4911-c8e3-3a9f-c3b4c25ccad0/logo_youtube_2024_q4_color-0-0-1x_U007emarketing-0-0-0-7-0-0-0-85-220.png/512x512bb.jpg",
    "category": "entertainment",
    "version": yt_version,
    "versionDate": rel["published_at"],
    "versionDescription": f"YTKACE {rel['tag_name']} based on YouTube {yt_version}. Official release: {rel['html_url']}",
    "downloadURL": ipa["browser_download_url"],
    "size": ipa["size"],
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
    "localizedDescription": "NeoFreeBird is an X/Twitter enhancer for iOS. IPA links directly to the official GitHub release (NeoFreeBird/app), sideloaded X build.",
    "iconURL": "https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/e4/8f/2f/e48f2fcc-d17c-0f27-1cb0-dec11d4cf809/ProductionAppIcon-0-0-1x_U007emarketing-0-8-0-85-220.png/512x512bb.jpg",
    "category": "social",
    "version": nfb_version,
    "versionDate": rel2["published_at"],
    "versionDescription": f"NeoFreeBird {rel2['tag_name']} based on X {nfb_version}. Official release: {rel2['html_url']}",
    "downloadURL": ipa2["browser_download_url"],
    "size": ipa2["size"],
    "minOSVersion": "15.0",
    "appPermissions": {"entitlements": [], "privacy": {}},
}

source = {
    "name": "孙先生的软件源",
    "identifier": "com.sun.source",
    "subtitle": "RyukGram + YTKACE + NeoFreeBird，下载链接直达官方项目",
    "description": "个人自建源：RyukGram、YTKACE、NeoFreeBird。所有 IPA 下载链接均指向官方项目文件，不重新打包。",
    "iconURL": ryuk["apps"][0].get("iconURL", ""),
    "tintColor": "0A84FF",
    "apps": [add_versions(ryuk["apps"][0]), add_versions(yt), add_versions(nfb)],
    "news": [],
}
json.dump(source, open("apps.json", "w"), ensure_ascii=False, indent=2)
print("updated:", [a["name"] + " " + a["version"] for a in source["apps"]])
