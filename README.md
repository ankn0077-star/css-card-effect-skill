# CSS 卡牌动效技能包

给网页静态卡面加上可交互的倾斜、视差、箔光扫光和跟随反光。纯 HTML/CSS/原生 JS，不需要 Node、Blender、Three.js 或网络请求。

## 快速使用

1. 进入 `example/`，把 `assets/source-card.jpg` 换成自己的原图。
2. 生成增强版卡面：

   ```bash
   python3 ../scripts/enhance_card.py assets/source-card.jpg assets/card-art.jpg
   ```

3. 直接打开 `example/index.html` 预览。

## 做一张新卡

1. 复制 `templates/index.html` 到新项目目录。
2. 在项目里建 `assets/`，放入自己的原图；运行后期脚本生成 `card-art.jpg`。
3. 确认 HTML 中图片路径为 `assets/card-art.jpg`。
4. 按 `references/parameters.md` 调整倾斜角度、视差、扫光和箔光强度。

## 文件说明

- `templates/index.html`：页面模板，CSS 和 JS 全部内联。
- `scripts/enhance_card.py`：Pillow 轻量后期脚本，只做亮度、对比、饱和、锐化和暗角。
- `references/parameters.md`：所有动效参数的位置、默认值和调整建议。
- `example/`：可直接运行的示例，含原图备份、增强版卡面和桌面/手机预览图。

## 完整压缩包

示例图片、增强版卡面和预览图都在压缩包内：

https://aka.doubaocdn.com/s/g6sxdpXpgW

仓库文本模板可直接复用；`example/assets/` 中的示例素材从压缩包解压获取，正式使用时替换为自己的卡面图。

## 环境要求

- 现代浏览器（Chrome、Edge、Safari、Firefox）。
- 后期脚本需要 Python 3 与 Pillow；如果只预览页面，不运行脚本也可以。
- 页面无外部依赖，断网可打开。
