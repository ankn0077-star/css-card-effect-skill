# CSS 卡牌动效技能

给网页静态卡面加上可交互的倾斜、视差、箔光扫光和跟随反光。纯 HTML/CSS/原生 JS，不需要 Node、Blender、Three.js 或网络请求。

## 下载

点仓库右上角绿色 **Code** 按钮 → **Download ZIP**，解压后即可使用。

## 两种用法

### 1. 装到豆包当技能用（推荐）

解压后把整个文件夹（含 `SKILL.md`、`agents/`、`templates/`、`scripts/`、`references/`）放进豆包的 `.user_skills` 目录，重启后即可被识别；之后对豆包说「使用 $css-card-effect 帮我做静态卡牌网页动效」。

### 2. 直接在浏览器里用

复制 `templates/index.html` 到项目目录，在同级建 `assets/` 放入自己的原图，运行后期脚本生成增强版：

```bash
python3 ../scripts/enhance_card.py assets/source-card.jpg assets/card-art.jpg
```

然后打开页面即可。`example/` 里是模板示例，需要替换成自己的卡面图；GitHub 仓库不携带示例图片。

## 做一张新卡

1. 复制 `templates/index.html` 到新项目目录。
2. 在项目里建 `assets/`，放入自己的原图；运行后期脚本生成 `card-art.jpg`。
3. 确认 HTML 中图片路径为 `assets/card-art.jpg`。
4. 按 `references/parameters.md` 调整倾斜角度、视差、扫光和箔光强度。

## 文件说明

- `templates/index.html`：页面模板，CSS 和 JS 全部内联。
- `scripts/enhance_card.py`：Pillow 轻量后期脚本，只做亮度、对比、饱和、锐化和暗角。
- `references/parameters.md`：所有动效参数的位置、默认值和调整建议。
- `agents/`：豆包技能识别配置。
- `example/`：模板示例页面，需自行放入卡面图。

## 环境要求

- 现代浏览器（Chrome、Edge、Safari、Firefox）。
- 后期脚本需要 Python 3 与 Pillow；只预览页面不运行脚本也可以。
- 页面无外部依赖，断网可打开。
