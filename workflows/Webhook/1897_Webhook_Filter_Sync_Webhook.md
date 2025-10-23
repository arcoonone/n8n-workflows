# Realtime Notion Todoist 2-way Sync Template

## 工作流概述

Automated workflow: Realtime Notion Todoist 2-way Sync Template. This workflow integrates 29 different services: stickyNote, scheduleTrigger, merge, switch, redis. It contains 264 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1897_Webhook_Filter_Sync_Webhook.json`
- **工作流名称**: Realtime Notion Todoist 2-way Sync Template
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, 自动触发, 自动触发, 定时触发, 自动触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 167 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Http Request**
- **Notion**
- **Redis**
- **Todoist**

## 工作流结构

- **功能节点**: 167 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 144 个连接

### 节点列表

#### 主要功能节点

1. **Get projects** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Get sections** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Get Notion Databases** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: database
4. **Prep Dropdown** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Prep Dropdown1** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Generate config** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Choose Notion Database** (`form`)
   - This form node performs automated tasks as part of the workflow.
8. **Choose Todoist Project** (`form`)
   - This form node performs automated tasks as part of the workflow.
9. **Verify security token** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Generate security token** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
11. **Store variables** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **Get variables** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Redirect to Auth Page** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
14. **OAuth redirect** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
15. **Exchange Tokens** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Respond with success** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
17. **Get Notion Database ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Get Todoist Project ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Notion-Todoist Sync Setup Helper** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
20. **Todoist Webhook Setup Helper** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
21. **Return config JSON** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
22. **Todoist** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: getAll
23. **Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
24. **Compare Datasets** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
25. **Exists/Completed in Notion** (`if`)
   - This if node performs automated tasks as part of the workflow.
26. **Get Todoist Task** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: get
27. **If Todoist ID exists** (`if`)
   - This if node performs automated tasks as part of the workflow.
28. **Store Todoist ID** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
29. **Mark as Incomplete in Todoist** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: reopen
30. **Mark as Completed in Todoist** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: close
31. **Delete Task in Todoist** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: delete
32. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
33. **Get Notion Task** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
34. **Update Task in Todoist** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
35. **Pick Todoist Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **Map Notion to Todoist** (`code`)
   - This code node performs automated tasks as part of the workflow.
37. **Update task in Todoist before closing** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
38. **Map Notion to Todoist1** (`code`)
   - This code node performs automated tasks as part of the workflow.
39. **Handle empty dates** (`code`)
   - This code node performs automated tasks as part of the workflow.
40. **Handle empty dates1** (`code`)
   - This code node performs automated tasks as part of the workflow.
41. **Handle empty dates2** (`code`)
   - This code node performs automated tasks as part of the workflow.
42. **Create task in Todoist** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
43. **Add project ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
44. **Lock Todoist ID** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
45. **Generate UUID** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
46. **Update section (Sync API)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
47. **Status changed** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
48. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
49. **Prepare Batching Items** (`set`)
   - This set node performs automated tasks as part of the workflow.
50. **Loop Over Items1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
51. **Status is Done** (`if`)
   - This if node performs automated tasks as part of the workflow.
52. **Lock Todoist ID1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
53. **Lock Todoist ID2** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
54. **Update task in Todoist** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
55. **Get mapped item** (`set`)
   - This set node performs automated tasks as part of the workflow.
56. **Get mapped item1** (`set`)
   - This set node performs automated tasks as part of the workflow.
57. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
58. **Prepare summary data** (`set`)
   - This set node performs automated tasks as part of the workflow.
59. **Prepare summary data1** (`set`)
   - This set node performs automated tasks as part of the workflow.
60. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
61. **Prepare summary data2** (`set`)
   - This set node performs automated tasks as part of the workflow.
62. **Filter out status changes** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
63. **Map Todoist to Notion** (`code`)
   - This code node performs automated tasks as part of the workflow.
64. **Map summary fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
65. **Convert to HTML Table** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: convertToHtmlTable
66. **Generate email body** (`html`)
   - This html node performs automated tasks as part of the workflow.
67. **Get mapped item2** (`set`)
   - This set node performs automated tasks as part of the workflow.
68. **Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
69. **Merge summary** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
70. **Globals** (`set`)
   - This set node performs automated tasks as part of the workflow.
71. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
72. **Differences exist1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
73. **Requires completion change1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
74. **Create task in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
75. **Update task in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
76. **Mark as Done in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
77. **Mark as Obsolete in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
78. **Mark as In Progress in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
79. **Only continue if not locked** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
80. **Lock Notion ID** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
81. **Check if Todoist ID is locked** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
82. **Update Description in Todoist** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: update
83. **Description has changed in Todoist** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
84. **Update Description in Todoist1** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: update
85. **Generate UUID1** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
86. **Update section (Sync API)1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
87. **Get Backlog Section ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
88. **Notion Task not found** (`if`)
   - This if node performs automated tasks as part of the workflow.
89. **Check if creating flag exists1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
90. **Only continue if flag does not exist1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
91. **Set creating flag1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
92. **Neither focussed nor planned1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
93. **Mark as Focussed in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
94. **Todoist trigger reference** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
95. **Get Notion Task2** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
96. **Notion Task found1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
97. **Switch by Event** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
98. **If event is not :deleted** (`if`)
   - This if node performs automated tasks as part of the workflow.
99. **Execution Data** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
100. **Execution Data1** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
101. **Execution Data2** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
102. **Execution Data3** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
103. **Execution Data4** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
104. **Globals1** (`set`)
   - This set node performs automated tasks as part of the workflow.
105. **Map Todoist to Notion1** (`code`)
   - This code node performs automated tasks as part of the workflow.
106. **Get Todoist Task1** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: get
107. **Get Notion Task1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
108. **Requires completion change** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
109. **Has been completed?** (`if`)
   - This if node performs automated tasks as part of the workflow.
110. **Differences exist** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
111. **Only continue if not locked1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
112. **Check if Notion ID is locked** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
113. **Get Notion task** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: databasePage
114. **Check if creating flag exists** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
115. **Only continue if flag does not exist** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
116. **Set creating flag** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
117. **Todoist ID exists?** (`if`)
   - This if node performs automated tasks as part of the workflow.
118. **Get todoist ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
119. **Todoist ID exists** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
120. **Get todoist ID1** (`set`)
   - This set node performs automated tasks as part of the workflow.
121. **Status changed but not empty** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
122. **Status is Obsolete?** (`if`)
   - This if node performs automated tasks as part of the workflow.
123. **Status is not Done** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
124. **Neither focussed nor planned** (`if`)
   - This if node performs automated tasks as part of the workflow.
125. **Notion trigger reference** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
126. **Notion Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
127. **Store Todoist ID1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
128. **Mark as Completed in Todoist1** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: close
129. **Update task in Todoist1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
130. **Globals2** (`set`)
   - This set node performs automated tasks as part of the workflow.
131. **Mark as Incomplete in Todoist1** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: reopen
132. **Generate UUID2** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
133. **Update section (Sync API)2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
134. **Lock Todoist ID4** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
135. **Delete Task in Todoist2** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: delete
136. **Map Notion to Todoist2** (`code`)
   - This code node performs automated tasks as part of the workflow.
137. **Get Todoist Task2** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: get
138. **Create task in Todoist1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
139. **Execution Data5** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
140. **Execution Data6** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
141. **Todoist Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
142. **Execute Workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
143. **Extract IDs** (`set`)
   - This set node performs automated tasks as part of the workflow.
144. **Split out Notion changes** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
145. **Body is array?** (`if`)
   - This if node performs automated tasks as part of the workflow.
146. **Switch by project** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
147. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
148. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
149. **Execute Workflow1** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
150. **Due date empty** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
151. **Has not been completed?** (`if`)
   - This if node performs automated tasks as part of the workflow.
152. **End here** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
153. **Retry limit reached** (`stopAndError`)
   - This stopAndError node performs automated tasks as part of the workflow.
154. **Set tries** (`set`)
   - This set node performs automated tasks as part of the workflow.
155. **Update tries** (`set`)
   - This set node performs automated tasks as part of the workflow.
156. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
157. **If tries left** (`if`)
   - This if node performs automated tasks as part of the workflow.
158. **Retry limit reached1** (`stopAndError`)
   - This stopAndError node performs automated tasks as part of the workflow.
159. **Set tries1** (`set`)
   - This set node performs automated tasks as part of the workflow.
160. **Update tries1** (`set`)
   - This set node performs automated tasks as part of the workflow.
161. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
162. **If tries left1** (`if`)
   - This if node performs automated tasks as part of the workflow.
163. **Set tries2** (`set`)
   - This set node performs automated tasks as part of the workflow.
164. **Update tries2** (`set`)
   - This set node performs automated tasks as part of the workflow.
165. **Wait2** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
166. **If tries left2** (`if`)
   - This if node performs automated tasks as part of the workflow.
167. **Retry limit reached2** (`stopAndError`)
   - This stopAndError node performs automated tasks as part of the workflow.
168. **Turn Markdown into Notion Blocks** (`code`)
   - This code node performs automated tasks as part of the workflow.
169. **Handle each block separately** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
170. **Append Notion Block** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: block

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

## 元数据

- **创建时间**: 2025-09-29T07:08:01.496367
- **更新时间**: 2025-09-29T07:08:01.496381
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
