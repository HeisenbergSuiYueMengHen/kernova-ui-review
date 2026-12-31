# Kernova UI 审查室

本库维护评审方法和可复现样本。产品源代码、组件和安装包在各自仓库管理。

[UI 审查](review/UI.md) · [动效审查](review/MOTION.md) · [完整流程](review/README.md) · [历史基线](review/BASELINE.md) · [界面创立](https://github.com/HeisenbergSuiYueMengHen/kernova-android-standards/blob/main/CREATE.md) · [项目治理](https://github.com/HeisenbergSuiYueMengHen/kernova)

## 日常工作

只需 Python 3.9+。按本次变更选范围，用一份卡片记录设计与结果。

```sh
python3 kui.py new editor
python3 kui.py feature tasks history --detail
python3 kui.py fix dock --out /tmp/dock.json
# 填写真实结果和证据，再执行同一范围复核
python3 kui.py fix dock --gate /tmp/dock.json
python3 review/review.py scan ../kernova-convert
```

可选区域为 home、editor、tasks、history、settings、dock、updates、custom、shared。反馈应包含对象、手势、失败结果与恢复路径。局部通过只覆盖选定范围。跨组件或正式验收需要全量复测和人工确认。

## 完整验收

克隆后打开 [离线审查台](review/index.html)。旧基线包含 18 条 UI 和 14 条运动规则，保留失败及未测状态。使用复测模板导出本轮报告后执行 `python3 review/review.py gate 本轮报告.json`。不带报告时检查的是旧版样本。CI 只验证工具、网页和证据的完整性，不能代替产品验收。历史基线来自模拟器和合成文件。

提交前清除真实用户文件、姓名、通知、账户、令牌和设备标识。保留匿名的设备类型、系统版本、字体倍率和证据摘要。规则变化后重新生成模板，历史结论不可平移。
