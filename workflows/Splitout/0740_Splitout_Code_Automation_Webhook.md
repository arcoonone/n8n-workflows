# YogiAI

## 工作流概述

Automated workflow: YogiAI. This workflow integrates 14 different services: stickyNote, httpRequest, code, scheduleTrigger, agent. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0740_Splitout_Code_Automation_Webhook.json`
- **工作流名称**: YogiAI
- **触发方式**: 定时触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **Google Sheets Tool**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 20 个连接

### 节点列表

#### 主要功能节点

1. **Azure OpenAI Chat Model2** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
2. **YogaLog** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
3. **Azure OpenAI Chat Model3** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
4. **Auto-fixing Output Parser** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
5. **Azure OpenAI Chat Model1** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
6. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
7. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
8. **PosesDatabase1** (`googleSheetsTool`)
   - This googleSheetsTool node performs automated tasks as part of the workflow.
9. **YogaLog2** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
10. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
11. **Trigger 2130 YogaPosesToday** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
12. **Azure OpenAI Chat Model5** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
13. **Get PoseName** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
14. **WritePosesToday** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
15. **RewritePosesToday** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
16. **Azure OpenAI Chat Model** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
17. **WriteJSONflex** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
18. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
19. **Auto-fixing Output Parser1** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
20. **Azure OpenAI Chat Model6** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
21. **Azure OpenAI Chat Model4** (`noOp`)
   - This lmChatAzureOpenAi node performs automated tasks as part of the workflow.
22. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Line Push with Flex Bubble** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **CombineAll** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Fix JSON** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.138441
- **更新时间**: 2025-09-29T07:07:53.138485
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
