# Notion to Clockify Sync Template

## 工作流概述

Automated workflow: Notion to Clockify Sync Template. This workflow integrates 13 different services: webhook, stickyNote, httpRequest, scheduleTrigger, merge. It contains 71 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1498_Stopanderror_Limit_Sync_Webhook.json`
- **工作流名称**: Notion to Clockify Sync Template
- **触发方式**: Webhook触发, 定时触发
- **节点数量**: 53 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Clockify**
- **Http Request**
- **Notion**

## 工作流结构

- **功能节点**: 53 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 24 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Globals** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
4. **Get first workspace ID** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 资源: workspace
5. **Compare Datasets** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
6. **Structure output** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
7. **Map values** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Map values1** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **No Operation** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
10. **Get active Clients from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
11. **Get active Clients from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: client
12. **If unmapped in Notion** (`if`)
   - This if node performs automated tasks as part of the workflow.
13. **Set new values** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Update Client in Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: client
15. **Get archived Client from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
16. **Create Client in Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 资源: client
17. **Store Clockify ID in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
18. **Remove Client from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: client
19. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
21. **Get active Projects from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
22. **Get active Projects from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: getAll
23. **Update Project in Clockify** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **Get completed Project from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
25. **Create Project in Clockify** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Remove Project from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: client
27. **Structure output1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
28. **No Operation1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
29. **Map values2** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Map values3** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Compare Datasets1** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
32. **If unmapped in Notion1** (`if`)
   - This if node performs automated tasks as part of the workflow.
33. **Set new values1** (`set`)
   - This set node performs automated tasks as part of the workflow.
34. **Store Clockify ID in Notion1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
35. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
36. **No Operation, do nothing2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
37. **Get active Tasks from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
38. **Get active Tasks from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: task
39. **Update Task in Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: task
40. **Get completed Task from Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
41. **Create Task in Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 资源: task
42. **Remove Task from Clockify** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: task
43. **Structure output2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
44. **No Operation2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
45. **Map values4** (`set`)
   - This set node performs automated tasks as part of the workflow.
46. **Map values5** (`set`)
   - This set node performs automated tasks as part of the workflow.
47. **Get active Projects from Clockify1** (`clockify`)
   - This clockify node performs automated tasks as part of the workflow.
   - 操作: getAll
48. **Compare Datasets2** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
49. **If unmapped in Notion2** (`if`)
   - This if node performs automated tasks as part of the workflow.
50. **Set new values2** (`set`)
   - This set node performs automated tasks as part of the workflow.
51. **Store Clockify ID in Notion2** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
52. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
53. **Limit1** (`limit`)
   - This limit node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:55.527282
- **更新时间**: 2025-09-29T07:07:55.527297
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
