# Automated Research Report Generation with OpenAI, Wikipedia, Google Search, and Gmail/Telegram

## 工作流概述

Automated workflow: Automated Research Report Generation with OpenAI, Wikipedia, Google Search, and Gmail/Telegram. This workflow integrates 18 different services: stickyNote, httpRequest, telegram, toolHttpRequest, code. It contains 43 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1341_Telegram_Splitout_Automate_Webhook.json`
- **工作流名称**: Automated Research Report Generation with OpenAI, Wikipedia, Google Search, and Gmail/Telegram
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Drive**
- **Google Sheets**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 59 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
3. **Search News** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
4. **Wikipedia** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
5. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
6. **Query Refiner** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
7. **Research AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
8. **Google Search Web** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
9. **SerpApi** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
10. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
11. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
12. **Input Validation** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Parse Research Output** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Merge Split Items** (`code`)
   - This code node performs automated tasks as part of the workflow.
15. **Store Research Metadata** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
16. **Generate PDF HTML** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Convert HTML to PDF** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Download PDF** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Send Research to Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
21. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
22. **Send PDF** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendDocument
23. **Executed by Main AI Agent** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
24. **Search Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
25. **If Node** (`if`)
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

- **创建时间**: 2025-09-29T07:07:56.960705
- **更新时间**: 2025-09-29T07:07:56.960717
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
