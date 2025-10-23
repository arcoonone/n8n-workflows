# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 18 different services: stickyNote, httpRequest, filter, textSplitterRecursiveCharacterTextSplitter, code. It contains 60 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0877_Splitout_Code_Create_Webhook.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: 自动触发, 手动触发
- **节点数量**: 37 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 37 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 65 个连接

### 节点列表

#### 主要功能节点

1. **Insert** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
2. **Search** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
3. **Recommend** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
4. **Qdrant MCP Server** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.
5. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
6. **Operation** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
7. **Compare** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
8. **Recommend API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Get Embeddings** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Preferences to Items** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Aggregate Embeddings** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
12. **Get Embeddings1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Aggregate Embeddings1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
14. **Group Search API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Has Results?** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Simplify Group Results** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Empty Compare Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Aggregate Compare Response** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
20. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
21. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
22. **Simplify Recommend Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Get Insert Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Get Search Response** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
25. **Insert Reviews** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
26. **Search Reviews** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
27. **Split Out Companies** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
28. **Filter By CompanyId** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
29. **Aggregate Recommend Response** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
30. **Has Results?1** (`if`)
   - This if node performs automated tasks as part of the workflow.
31. **Empty Compare Response1** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
33. **ListCompanies** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
34. **List by Facet API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
35. **Create Facet Index** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
36. **Create Collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
37. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.410785
- **更新时间**: 2025-09-29T07:07:53.410800
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
