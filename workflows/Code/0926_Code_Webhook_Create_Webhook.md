# Googlesheets Workflow

## 工作流概述

Automated workflow: Googlesheets Workflow. This workflow integrates 11 different services: webhook, stickyNote, itemLists, code, merge. It contains 69 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0926_Code_Webhook_Create_Webhook.json`
- **工作流名称**: Googlesheets Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 48 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 48 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 39 个连接

### 节点列表

#### 主要功能节点

1. **Append Material Request** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
2. **Get Approvals** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
3. **Standardize Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Update Stock** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Receive Issue Request** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
6. **Send Approval Request** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
7. **Prepare Approval** (`code`)
   - This code node performs automated tasks as part of the workflow.
8. **Create Record Issue** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
9. **Search Product ID** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
10. **Searck Issues** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
11. **Update Current Stck** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
12. **Merge Lookups** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
13. **Update Current Stock1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
14. **LookUp Current stock1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
15. **Low stock Detection1** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
17. **Append Raw Materials** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
18. **Calculate Total Price** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Calculate Updated Current Stock** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Validate Quantity Received** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Initialize New Product stock** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
22. **Update Current Stock** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
23. **LookUp Current stock** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
24. **New Row Current Stock** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
25. **Current Stock Update** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
26. **Search Current Stock** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
27. **Format response** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
   - 操作: removeDuplicates
28. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
29. **Low stock Detection2** (`code`)
   - This code node performs automated tasks as part of the workflow.
30. **Receive Raw Materials Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
31. **Standardize Raw Material Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Lookup Existing Stock** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
33. **Check If Product ID Exists** (`if`)
   - This if node performs automated tasks as part of the workflow.
34. **New Record Row** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
35. **Trigger Low Stock Alert** (`if`)
   - This if node performs automated tasks as part of the workflow.
36. **Send Low Stock Email Alert** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
37. **Low Stock Email Alert** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
38. **Validate Issue Request Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
39. **Verify Requested Quantity** (`code`)
   - This code node performs automated tasks as part of the workflow.
40. **Check Available Stock for Issue** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
41. **Format Approval Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
42. **Verify Approval Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
43. **Retrieve Issue Request Details** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
44. **Process Approval Decision** (`if`)
   - This if node performs automated tasks as part of the workflow.
45. **Get Stock for Issue Update from Current** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
46. **Update Stock After Issue** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
47. **Materials Issue Table Update** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
48. **Is Stock is Low** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.027446
- **更新时间**: 2025-09-29T07:07:43.027469
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
