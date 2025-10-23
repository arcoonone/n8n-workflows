# OpenAI Assistant for Hubspot Chat

## 工作流概述

Automated workflow: OpenAI Assistant for Hubspot Chat. This workflow integrates 10 different services: webhook, stickyNote, httpRequest, wait, airtable. It contains 59 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1990_Wait_Code_Automation_Webhook.json`
- **工作流名称**: OpenAI Assistant for Hubspot Chat
- **触发方式**: Webhook触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 109 个连接

### 节点列表

#### 主要功能节点

1. **getHubspotMessage** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **OpenAi Create Thread** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **OpenAI Run** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Get Run** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Get Last Message** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Completed, Action or Inprogress** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
8. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
9. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
10. **Submit Data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Select Function** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
12. **Code1** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Wait2** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
14. **HTTP Request1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Submit Data1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Wait3** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
18. **respondHubspotMessage1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Airtable** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
21. **IF1** (`if`)
   - This if node performs automated tasks as part of the workflow.
22. **createThread** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
23. **OpenAI Run1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **IF2** (`if`)
   - This if node performs automated tasks as part of the workflow.
25. **OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 资源: assistant
26. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.792268
- **更新时间**: 2025-09-29T07:07:59.792288
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
