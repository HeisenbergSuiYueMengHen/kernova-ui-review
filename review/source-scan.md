# 人工复核候选

仅定位源码，结果不参与通过判定。

## 解释文案和次要层级 54 

- app/src/main/java/com/kernova/convert/Canvas.kt L47  StudioHint("音频没有可裁剪的画面")
- app/src/main/java/com/kernova/convert/Canvas.kt L255  if (!full && cropping) StudioHint("拖动边框裁剪，拖动框内移动选区")
- app/src/main/java/com/kernova/convert/Canvas.kt L256  if (!cropping && d.tool == Tool.PDF && paper == null) StudioHint("超长图片请改用固定纸张")
- app/src/main/java/com/kernova/convert/Canvas.kt L436  StudioHint("长按拖动排序 · 点选右上角批量操作")
- app/src/main/java/com/kernova/convert/Editor.kt L225  StudioHint("广色域或高位深输入  ·  导出为 8 位 sRGB")
- app/src/main/java/com/kernova/convert/Editor.kt L237  style = type.bodySmall,
- app/src/main/java/com/kernova/convert/Editor.kt L243  style = type.bodySmall,
- app/src/main/java/com/kernova/convert/Editor.kt L334  StudioHint("旋转角度  ${item.turn*90}°")
- app/src/main/java/com/kernova/convert/Editor.kt L414  if (o.target == "TXT") StudioHint("纯文本不包含手绘标注")
- app/src/main/java/com/kernova/convert/Editor.kt L466  StudioHint(
- app/src/main/java/com/kernova/convert/Editor.kt L540  StudioHint("最长边 · 只缩小不放大")
- app/src/main/java/com/kernova/convert/Editor.kt L613  Note(o.summary(d.tool))
- app/src/main/java/com/kernova/convert/Editor.kt L672  fun StudioHint(text: String) {
- app/src/main/java/com/kernova/convert/Editor.kt L676  style = type.bodySmall,
- app/src/main/java/com/kernova/convert/Home.kt L101  Text("文件仅在本机处理", style = type.bodySmall, color = colors.onSurfaceVariant)
- app/src/main/java/com/kernova/convert/Home.kt L180  val hints = listOf("整理 · 裁剪 · 标注", "PNG · JPG · HEIC", "MP4 · MOV · MKV", "MP3 · FLAC · WAV")
- app/src/main/java/com/kernova/convert/Home.kt L225  Text(hint, style = type.bodySmall, color = colors.onSurfaceVariant)
- app/src/main/java/com/kernova/convert/Inspector.kt L61  StudioHint(
- app/src/main/java/com/kernova/convert/Inspector.kt L72  StudioHint(
- app/src/main/java/com/kernova/convert/Inspector.kt L75  StudioHint("点右上角导出，完成后选择保存位置")
- app/src/main/java/com/kernova/convert/Inspector.kt L78  StudioHint("输入编码 · 文字乱码时可手动选择")
- app/src/main/java/com/kernova/convert/Inspector.kt L82  StudioHint("输出格式")
- app/src/main/java/com/kernova/convert/Inspector.kt L87  if (item.container == "json") StudioHint("转表格时请使用对象数组")
- app/src/main/java/com/kernova/convert/Inspector.kt L101  StudioHint("裁剪只改变可见范围，不能用于遮盖敏感信息")
- app/src/main/java/com/kernova/convert/Inspector.kt L103  "TXT" -> StudioHint("读取所选整页的文字层，包含裁剪区域外的文字。扫描件需要 OCR。")
- app/src/main/java/com/kernova/convert/Inspector.kt L176  Note("不支持重排签名文档。交互表单可能失效，请保留原件。")
- app/src/main/java/com/kernova/convert/Inspector.kt L182  Note(o.summary(d.tool))
- app/src/main/java/com/kernova/convert/MediaEditor.kt L208  StudioHint(item.info)
- app/src/main/java/com/kernova/convert/MediaEditor.kt L211  if (failed) StudioHint("系统播放器无法试听此编码，仍可尝试导出")
- app/src/main/java/com/kernova/convert/MediaEditor.kt L225  Text("/  " + timeCode(duration), style = type.bodySmall, color = secondaryInk)
- app/src/main/java/com/kernova/convert/MediaEditor.kt L230  style = type.bodySmall,
- app/src/main/java/com/kernova/convert/MediaEditor.kt L313  StudioHint(
- app/src/main/java/com/kernova/convert/MediaEditor.kt L339  StudioHint("拖动两端截取 · 已选 ${timeCode(item.untilMs-item.start)}")
- app/src/main/java/com/kernova/convert/MediaEditor.kt L391  } else StudioHint("时长未知，将转换整个文件")
- app/src/main/java/com/kernova/convert/MediaEditor.kt L394  if (p.animated || !d.items.any { it.audio }) StudioHint("此输入或输出格式不含音频")
- app/src/main/java/com/kernova/convert/MediaEditor.kt L429  if (p.audio) StudioHint("仅提取音频，画面设置不生效")
- app/src/main/java/com/kernova/convert/Options.kt L26  fun Note(text: String, warn: Boolean = false) {
- app/src/main/java/com/kernova/convert/Options.kt L29  style = type.bodySmall,
- app/src/main/java/com/kernova/convert/Options.kt L112  Note(
- app/src/main/java/com/kernova/convert/Options.kt L139  Note("首页约 $w × $h 像素，像素缓冲约 ${sizeLabel(w*h*4)}。整页渲染，白色背景。")
- app/src/main/java/com/kernova/convert/Options.kt L155  Note(
- app/src/main/java/com/kernova/convert/Options.kt L169  Note(if (invalid) "请输入 1 至 30000" else "保留宽高比例，只缩小不放大。", invalid)
- app/src/main/java/com/kernova/convert/Options.kt L190  if (pdf && o.background == Backdrop.TRANSPARENT) Note("透明区域会保留，部分 PDF 阅读器仍会显示白色纸张。")
- app/src/main/java/com/kernova/convert/Options.kt L201  Note("输出会重新编码，不复制源文件定位等元数据。")
- app/src/main/java/com/kernova/convert/Tasks.kt L44  Note("请保持应用在前台。中断后可从草稿重新开始。")
- app/src/main/java/com/kernova/convert/Tasks.kt L171  item { Note("临时结果留在应用内，清除或替换任务时会删除。另存的文件不受影响。") }
- app/src/main/java/com/kernova/convert/Tasks.kt L192  Note(sizeLabel(o.bytes) + " · " + if (o.saved.isEmpty()) "待保存" else "已保存")
- app/src/main/java/com/kernova/convert/Tasks.kt L196  if (location.isNotBlank()) Note(location.replace("primary:", "内部存储 / "))
- app/src/main/java/com/kernova/convert/Tasks.kt L286  items(paragraphs) { Text(it, style = type.bodySmall) }
- app/src/main/java/com/kernova/convert/Tasks.kt L312  Note("最多保留最近 40 次保存记录。关闭后不再新增，可在历史页清空已有记录。")
- app/src/main/java/com/kernova/convert/Tasks.kt L319  Note("应用不申请联网权限。导入文件、草稿和待保存的结果保存在应用私有空间。可在任务页清除。")
- app/src/main/java/com/kernova/convert/Tasks.kt L320  Note("如果选择云盘中的文件或保存到云目录，系统文件提供方可能联网。需要完全离线时请选择本地目录。")
- kui/core/src/main/java/com/kernova/kui/Components.kt L57  Text(detail, style = type.bodySmall, color = colors.onSurfaceVariant)
- kui/core/src/main/java/com/kernova/kui/Theme.kt L87  bodySmall = TextStyle(fontSize = 13.sp, lineHeight = 19.sp),

## 小于 14 sp 的显式字号 6 

- app/src/main/java/com/kernova/convert/Canvas.kt L317  fontSize = 11.sp,
- app/src/main/java/com/kernova/convert/Canvas.kt L370  fontSize = 10.sp,
- app/src/main/java/com/kernova/convert/Editor.kt L693  Text(name, fontSize = 13.sp, color = Color(0xffd8e4f9))
- app/src/main/java/com/kernova/convert/Home.kt L156  fontSize = 12.sp,
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L97  fontSize = 12.sp,
- kui/core/src/main/java/com/kernova/kui/Theme.kt L87  bodySmall = TextStyle(fontSize = 13.sp, lineHeight = 19.sp),

## 边界与层叠 9 

- app/src/main/java/com/kernova/convert/Canvas.kt L226  .shadow(10.dp)
- app/src/main/java/com/kernova/convert/Canvas.kt L383  HorizontalDivider(color = Color(0xff2d3645))
- app/src/main/java/com/kernova/convert/Home.kt L164  HorizontalDivider(
- app/src/main/java/com/kernova/convert/Tasks.kt L307  HorizontalDivider(color = colors.outlineVariant)
- kui/core/src/main/java/com/kernova/kui/Components.kt L70  Surface(color = colors.surface, shadowElevation = 1.dp) {
- kui/core/src/main/java/com/kernova/kui/Components.kt L212  HorizontalDivider(color = colors.outlineVariant)
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L8  import androidx.compose.foundation.selection.selectable
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L78  .selectable(active, role = Role.Tab, onClick = { choose(i) })
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L142  .selectable(active, role = Role.RadioButton, onClick = { change(i) }),

## 动画与时序 15 

- app/src/main/java/com/kernova/convert/Canvas.kt L331  animateDpAsState(
- app/src/main/java/com/kernova/convert/Canvas.kt L333  spring(.65f, 460f),
- app/src/main/java/com/kernova/convert/MainActivity.kt L271  AnimatedContent(
- app/src/main/java/com/kernova/convert/MainActivity.kt L274  (fadeIn(tween(180)) +
- app/src/main/java/com/kernova/convert/MainActivity.kt L275  slideInHorizontally(spring(.9f, 450f)) {
- app/src/main/java/com/kernova/convert/MainActivity.kt L277  }) togetherWith fadeOut(tween(110))
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L33  animateFloatAsState(
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L35  spring(dampingRatio = .64f, stiffness = 410f),
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L69  animateFloatAsState(
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L71  spring(.47f, 380f),
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L74  val c by animateColorAsState(if (active) tint else inactive, label = "tone")
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L109  AnimatedContent(
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L112  (fadeIn(tween(150)) + slideInVertically(spring(.81f, 530f)) { it / 4 }) togetherWith
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L113  fadeOut(tween(90))
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L135  animateColorAsState(

## 手势与替代操作 9 

- app/src/main/java/com/kernova/convert/Canvas.kt L190  Modifier.pointerInput(key) {
- app/src/main/java/com/kernova/convert/Canvas.kt L191  detectTapGestures(
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L168  .systemGestureExclusion()
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L170  .pointerInput(crop) {
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L174  detectDragGestures(
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L266  Modifier.fillMaxWidth().systemGestureExclusion().padding(horizontal = 24.dp).height(64.dp)
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L278  .pointerInput(start, end) {
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L352  Modifier.systemGestureExclusion()
- kui/core/src/main/java/com/kernova/kui/StudioControls.kt L354  .pointerInput(pen, width) {

## 数据边界 24 

- app/src/main/java/com/kernova/convert/DocumentEngine.kt L311  temp.delete()
- app/src/main/java/com/kernova/convert/Engine.kt L103  file.delete()
- app/src/main/java/com/kernova/convert/Engine.kt L498  file.delete()
- app/src/main/java/com/kernova/convert/Engine.kt L505  results.filterNot { it.index in finished }.forEach { result(it).delete() }
- app/src/main/java/com/kernova/convert/Engine.kt L538  file.delete()
- app/src/main/java/com/kernova/convert/Engine.kt L679  completed.filter { it !in keep }.forEach { result(it).delete() }
- app/src/main/java/com/kernova/convert/MainActivity.kt L364  vm.reset()
- app/src/main/java/com/kernova/convert/MediaEngine.kt L160  temp.delete()
- app/src/main/java/com/kernova/convert/MediaEngine.kt L260  temp.delete()
- app/src/main/java/com/kernova/convert/MediaEngine.kt L293  png.delete()
- app/src/main/java/com/kernova/convert/MediaEngine.kt L365  tmp.delete()
- app/src/main/java/com/kernova/convert/Tasks.kt L259  vm.clearHistory()
- app/src/main/java/com/kernova/convert/Workspace.kt L117  ?.forEach { it.delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L121  ?.forEach { it.delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L147  fun clearHistory() {
- app/src/main/java/com/kernova/convert/Workspace.kt L153  resolver.releasePersistableUriPermission(
- app/src/main/java/com/kernova/convert/Workspace.kt L230  fun reset() {
- app/src/main/java/com/kernova/convert/Workspace.kt L244  old.forEach { it.delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L245  output.forEach { it.delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L250  result?.outputs?.forEach { engine.result(it).delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L430  result?.outputs?.forEach { engine.result(it).delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L445  obsolete.forEach { it.delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L453  files.forEach { engine.source(it).delete() }
- app/src/main/java/com/kernova/convert/Workspace.kt L542  runCatching { created?.delete() }
