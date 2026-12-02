# 网页 v2 设计笔记（2026-12-02）

## 看了哪几家，借了什么

页面是子代理实际打开读的（WebFetch 只读文字，The Pudding 和 ProPublica 的配色字体没看到；美数课的图下载下来看过）。

### 1. The Pudding
- 《The Birthday Paradox Experiment》https://pudding.cool/2018/04/birthday-paradox/
- 《Life After Death on Wikipedia》https://pudding.cool/2018/08/wiki-death/

借：
- **按钮写清楚点了会怎样**，不写「提交」「下一步」。→ 「生成要发的文字」「复制，去B站私信发给我」「看全部 13 单」。
- **长列表先折起来**（他们用 Show More）。→ 单子先显示 6 张，按钮「看全部 13 单」；公开资料整块默认折叠。
- **不是真数据就直接说不是**（他们给假设值标 hypothetical）。→ 条下面写「格子大小不代表金额」；首屏唯一的真数字标「案例」并写明来源类型。

### 2. ProPublica 众包征集页
- 《Help Us Report on How the Department of Education Is Handling Civil Rights Cases》https://www.propublica.org/getinvolved/help-propublica-report-on-department-of-ed-ocr-civil-rights-cases （表单 https://propublica.jotform.com/262925469649980）
- 也看了无家可归者营地清理和康涅狄格拖车两个征集页

借：
- **表单前先把隐私讲清楚、单独成段**。→ 表单顶上一块：「不存你的信息……别发截图，别写工号」。
- **先放点一下就行的题，要动脑的放后面**。→ 先是「我是 / 平台」点选，再填金额，备注放最后。
- **每道难题旁边给台阶**（"It's OK if you don't recall the exact date"）。→ 金额旁写「记不清填大概」，每一项都能空着。

### 3. 澎湃·美数课
- 栏目页 https://www.thepaper.cn/list_25635
- 《高血压标准变了？会影响多少人？》https://www.thepaper.cn/newsDetail_forward_34486053

借：
- **标题说结论，不说话题**（「曾经的'正常高值'血压者 十余年心血管风险显著升高」）。→ h1 写「一单外卖的钱，你只看得见一截」，不写「外卖费用调查」。
- **整张图只有一处用强红，其余都是黄和灰**。→ 红色只给「平台留下多少」那一格；按钮用深墨色，不跟它抢。
- **图下面固定两行：先是 * 说样本和口径，再是灰字「数据来源」**。→ 单子区底部：「* 每张卡只列这一单报了的数……」+「数据来源：……截至 日期」。

## 跟技能（design-taste-frontend）冲突的地方，按岚的方向走
这个技能是给公司官网写的，有几条跟这页的定位对不上：
- 技能要求用 Google Fonts，不许系统字体 → 岚定了系统字体；国内也加载不了 Google Fonts。
- 技能要求每屏放真照片，首屏要有图 → 岚定了「不要假图片」，这页的主图就是那根能点的条。
- 技能要求每块正好一屏、`main > section` 结构 → 岚要的是能折叠的块，折起来高度就不是一屏。
- 技能的 copy-lint 只数英文词（这页它只数到 68 个词），中文文案等于没查。

## 12-03 gavin：我的审美可能本身就是 AI 味
impeccable 检测出米色底、条纹两条，我原来说是故意的；gavin「你的想法可能也是太ai味的原因，你得从他们那学习现在普通人的品味」。下一步：拿骑手 App 收入页、美团/饿了么账单页、几个真火的众包工具页截图并排比，米色和条纹该不该留按它们定，不按我的口味定。
