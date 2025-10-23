# Switch Workflow

## 工作流概述

Automated workflow: Switch Workflow. This workflow integrates 15 different services: webhook, filter, httpRequest, stickyNote, splitInBatches. It contains 67 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1257_Code_Webhook_Automation_Webhook.json`
- **工作流名称**: Switch Workflow
- **触发方式**: Webhook触发, 手动触发
- **节点数量**: 36 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 36 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 58 个连接

### 节点列表

#### 主要功能节点

1. **Event Type** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
2. **Get Prompt Fields** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Get File Data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Extract from File** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
5. **Get Result** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
7. **Row Reference** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
8. **Generate Field Value** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
9. **Fields to Update** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Loop Over Items1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
11. **Row Ref** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
12. **Get File Data1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Extract from File1** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
14. **Get Result1** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Generate Field Value1** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
16. **Filter Valid Rows** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
17. **Filter Valid Fields** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
18. **Event Ref** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
19. **Event Ref1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
20. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
21. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
22. **Get Webhook Payload** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Parse Event** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Get Table Schema** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: getSchema
   - 资源: base
25. **Fetch Records** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
26. **Update Row** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
27. **Get Row** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
28. **Add Row ID to Payload** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Update Record** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
30. **Airtable Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
31. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
32. **Set Airtable Vars** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Get Table Schema1** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: getSchema
   - 资源: base
34. **Get "Input" Field** (`set`)
   - This set node performs automated tasks as part of the workflow.
35. **RecordsChanged Webhook** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
36. **FieldsChanged Webhook** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.108672
- **更新时间**: 2025-09-29T07:07:43.108692
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
