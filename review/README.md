# KUI 界面与动效审查 v1.0

**[打开离线审查页](index.html)**　·　[界面规范](UI.md)　·　[动效规范](MOTION.md)　·　[Convert 2.0.0 基线](BASELINE.md)

解压后用浏览器打开 index.html。资料独立于 App，评审时无需安装插件或联网。首版方法可供 Kernova 系列复用，首批实例针对 Android Convert。未改动现有产品。

## 一次完整审查

| 阶段 | 评审工作 | 交付条件 |
|---|---|---|
| 01 明确任务 | 产品负责人写出使用者、目标对象、最高频动作、不可丢失的数据和退出路径 | 一句话讲清主动作和后果。分开工作区、临时输出、历史和原件 |
| 02 实走原版 | 设计评审用真实内容走一遍，不先读源码。记录首眼对象、首触、犹豫、误触和恢复 | 每条发现附状态、可复现输入与截图或录屏。把用户反馈、实测和推测分开 |
| 03 界面评审 | 先做文字遮挡、结构和层级检查，再看组件、触控、颜色、字号和窗口 | [U01–U18](index.html#U01) 逐项复核。去掉常驻说明后仍能预判动作、状态与风险 |
| 04 动效评审 | 观察按下、跟手、提交、取消、回弹和稳定，再反向、连点、关闭动画重跑 | [M01–M14](index.html#M01) 逐项取证。源码存在弹簧参数不能证明手感合格 |
| 05 工程定位 | Android 工程师核对语义树、业务生命周期、热区、状态层和性能记录 | 标清可见事实、代码线索与待证实根因。静态检查只读源码 |
| 06 复测归档 | 复核者用同样的数据集重跑，比较改动前后和相邻组件 | 导出报告、校验记录、人工复核证据再签字。不得直接覆盖旧基线 |

一个人可分角色执行。没有用户试用或独立人工复核时如实标为待测。固定样本、主题、字体、系统导航和动画倍率。移植到其他产品时更换对象、操作和证据，不继承旧产品的通过状态。

## 设计决策如何进入 KUI

- **通用规则**管理字号、层次、触控、可访问名称、空间运动和效果运动。按界面与动效分开维护。候选回弹上限、尺寸和时长是 KUI 初始设计选择。
- **组件合同**声明对象、输入、状态、取消、数据影响和测试样本。任务和历史共享文件行手势，实际后果由业务页面决定。至少用两个真实场景验证后再提取共享行为。
- **场景库**见 [checks.json](checks.json)。包含稳定编号、作用域、严重度、复现步骤、验收条件、基线发现、证据和源码定位。规则变化后版本指纹也变化。复测表不改原判据。
- **回归资产**保留原始画面、过程、环境和文件摘要。首轮不接入应用工程。后续把稳定的判据分别落到截图、语义行为、可控时钟或性能测试。规则变更记录原因、失败样本和可接受的对照。
- **与 0.1 草案的关系**。工具副标题、12 sp 常驻标签、结果页重复堆信息等早期建议改按 U01、U02、U05 审查。4 dp 布局基线、主题语义和触控约定继续适用。这里记录审查标准，不直接修改 App。

## 如何审查模板感

设计判断与技术检查分别记录。不把命中次数当成“AI 味”分数。

1. 遮住说明、格式串、口号与重复图标。隐藏后对象、动作、状态和后果不变，就删。图标含义不唯一时使用醒目的动词。
2. 换成长中文、同名、文件失效、单项和百项。若必须逐张读相同大卡才能选择，先重审页面结构。
3. 忽略装饰色和阴影，检查层级、选择与危险操作是否仍可分辨。容器需要能说明分组、遮挡或操作用途。
4. 不给教程，请使用者找第二个输出，只移除它的历史记录，再确认原件仍在。记录首触、误触和恢复路径，未测试不能判定图标清楚。
5. 冻结中间帧并打断动作。删掉不传递信息又抢视线的运动。精确拖动不为弹性让步。

## 门槛

| 严重度 | 判定范围 | 放行条件 |
|---|---|---|
| P0 | 潜在数据损失、隐私边界不清或关键任务不可完成 | 必须实测通过 |
| P1 | 高频操作不直观、明显误触、核心层级错位、关键状态或无障碍动作缺失 | 必须实测通过 |
| P2 | 局部节奏、视觉细节、非关键路径 | 通过或明确登记理由、证据、负责人和复核日期后延期 |

通过、待整改、待测、延期分别为 P、F、?、D。优先级表示风险，不能当成已经发生的故障。不以平均分抵扣问题。待整改和待测均阻塞本轮设计验收。每个新构建从待测开始，需新的证据和结论。脚本校验字段和一致性，不能代替人工核对证据与签字，不会阻断 Gradle 构建。

## 使用方法

1. 默认展示底栏三态。M02、M03 可切换跨两格、连续改选与按住，配合 0.25 倍播放和轨迹。曲线由低到高表示工具、任务、历史三个水平位置。
2. “开始复测”填写构建、评审人和设备。按项填证据路径与结果，保留基线观察作对照。记录暂存在内存，关页前导出 JSON。下次可重新导入。新证据放独立目录，不能拿旧版截图当修复证明。
3. 本目录下可用 Python 3.9+ 运行以下命令。除像素复算外均只依赖标准库。

```sh
python3 review.py check
python3 review.py gate
python3 review.py gate 本轮复测.json
python3 review.py scan /实际路径/android > 本轮源码线索.md
python3 review.py build
python3 -m unittest -v test_review
```

check 校验规则、网页指纹和证据摘要。gate 不带参数时检查原版，预期退出 1。0 表示记录符合条件，1 表示阻塞，2 表示输入损坏、缺字段或版本不符。scan 仅定位候选位置，见[现有扫描结果](source-scan.md)。build 根据 template.html 和规则重新生成 index.html。

## 参考方法

- [Impeccable](https://github.com/pbakaus/impeccable) 将设计批评、技术核查、删减与精修分开。KUI 借鉴评审顺序。UI/UX Pro Max 用于补充触控、视觉节奏与打断检查。
- [NN/g 可用性原则](https://www.nngroup.com/articles/ten-usability-heuristics/) 对应状态可见、用户控制、错误预防和简洁表达。[GOV.UK 贡献标准](https://design-system.service.gov.uk/community/contribution-criteria/) 用于筛选进入共享库的模式。
- [Compose 触控与语义默认值](https://developer.android.com/develop/ui/compose/accessibility/api-defaults)、[可访问自定义动作](https://developer.android.com/develop/ui/compose/accessibility/semantics)、[侧滑](https://developer.android.com/develop/ui/compose/touch-input/user-interactions/swipe-to-dismiss) 与 [系统边缘手势](https://developer.android.com/develop/ui/views/touch-and-input/gestures/gesturenav) 确定平台行为。双向露出、点按确认是本项目选择。
- [Material MotionScheme](https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme)、[Compose 弹簧与打断](https://developer.android.com/develop/ui/compose/animation/customize) 和 [时长倍率](https://developer.android.com/reference/kotlin/androidx/compose/ui/MotionDurationScale) 用于运动分层和关闭动画检查。
- [截图基准](https://developer.android.com/training/testing/ui-tests/screenshot)、[动画测试时钟](https://developer.android.com/develop/ui/compose/animation/testing) 与 [Macrobenchmark 指标](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-metrics) 分别对应静止画面、过程与真机性能取证。
- [文字对比](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文字对比](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) 与 [拖动替代](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) 作为可访问性参考。本轮不构成 WCAG 符合性认证。
