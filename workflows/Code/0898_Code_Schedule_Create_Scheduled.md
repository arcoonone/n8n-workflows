# Memorybufferwindow Workflow

## 工作流概述

Automated workflow: Memorybufferwindow Workflow. This workflow integrates 18 different services: stickyNote, httpRequest, formTrigger, code, scheduleTrigger. It contains 62 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0898_Code_Schedule_Create_Scheduled.json`
- **工作流名称**: Memorybufferwindow Workflow
- **触发方式**: 自动触发, 定时触发, 自动触发
- **节点数量**: 33 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 66 个连接

### 节点列表

#### 主要功能节点

1. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
2. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
4. **GPT 4o** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **Generate HTML** (`html`)
   - This html node performs automated tasks as part of the workflow.
6. **Send Stock Analysis** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
7. **Adjust HTML Colors** (`code`)
   - This code node performs automated tasks as part of the workflow.
8. **Think** (`noOp`)
   - This toolThink node performs automated tasks as part of the workflow.
9. **Generate Variables For API** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Set Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Get News Data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Analyse API Input** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Workflow Input Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
14. **Download Chart** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Get Chart URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Get Price History** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Get Bollinger Bands** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Get MACD** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **Calculate Support Resistance** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Organizing Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
22. **Merge-2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
23. **ChatGPT 4o** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
24. **Set Variable** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Warp as JSON for GPT** (`code`)
   - This code node performs automated tasks as part of the workflow.
26. **Set Final Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Set Stock Symbol and API Key** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **First Technical Analysis** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
29. **Schedule Trigger1** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
30. **Technical Analysis Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
31. **Trends Analysis Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
32. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
33. **Refine Text** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.974938
- **更新时间**: 2025-09-29T07:07:42.974965
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
