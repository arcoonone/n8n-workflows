# Set Workflow

## 工作流概述

Automated workflow: Set Workflow. This workflow integrates 10 different services: webhook, itemLists, stickyNote, airtable, code. It contains 123 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0829_Webhook_Code_Create_Webhook.json`
- **工作流名称**: Set Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 47 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 47 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 70 个连接

### 节点列表

#### 主要功能节点

1. **Input Arguments** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **Format response** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
   - 操作: concatenateItems
3. **Sort** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
   - 操作: sort
4. **Available Start Times & Ranges** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Flatten Slots** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Enrich Date** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Build Response Payload** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Booking Payload** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Success Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Escape Json** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Has all information** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **Getslot_tool** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
13. **Check Availability** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 资源: calendar
14. **Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
15. **Check if time is available or not** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Time available (true) & Call_id** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Get All Calendar Events** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: getAll
18. **Extract start, end and name** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Convert into Json format for Vapi** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Response to Vapi** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
21. **bookslots_tool** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
22. **Input Arguments from booking tools** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Convert time to CST America / Chicago** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Create Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
25. **Respond to Vapi** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
26. **If the booking is confirmed then true** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **Information to be Saved in Airtable** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Logs the confirmed booking details** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
29. **Updateslots_tool** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
30. **Input Arguments from updateslot tool** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Checks if required info is provided.** (`if`)
   - This if node performs automated tasks as part of the workflow.
32. **Finds original appointment** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
33. **Update Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: update
34. **Updates Airtable record** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
35. **Response & call_id** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **Respond to Vapi about Updating slots** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
37. **CancelSlots_tool** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
38. **Input Arguments from cancelslot tool** (`set`)
   - This set node performs automated tasks as part of the workflow.
39. **Checks if required info is provided for cancelation** (`if`)
   - This if node performs automated tasks as part of the workflow.
40. **Finds the appointment record** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
41. **Delete Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: delete
42. **Update Airtable record** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
43. **Call_id & Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
44. **Respond to Vapi about cancelation** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
45. **call_results** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
46. **All Input Arguments** (`set`)
   - This set node performs automated tasks as part of the workflow.
47. **Save all information** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert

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

- **创建时间**: 2025-09-29T07:08:00.794658
- **更新时间**: 2025-09-29T07:08:00.794672
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
