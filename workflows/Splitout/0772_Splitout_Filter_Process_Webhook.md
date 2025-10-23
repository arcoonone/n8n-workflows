# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 11 different services: stickyNote, httpRequest, filter, splitInBatches, lmChatGoogleGemini. It contains 49 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0772_Splitout_Filter_Process_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 77 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
3. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
4. **Get image from unsplash2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
6. **Get image from unsplash3** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Transform to base** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
8. **Call Gemini API1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
10. **AI Agent2** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
11. **Google Gemini Chat Model1** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
12. **Get image from unsplash4** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Get PDF file** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Get image from unsplash** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Call Gemini API with PDF** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Call Gemini API with Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Transform to base64 (image)** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
18. **Transform to base64 (pdf)** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
19. **Define Multiple Image URLs** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Split Out to multiple items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
21. **Define URLs And Prompts** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Filter (optional)** (`filter`)
   - This filter node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.143168
- **更新时间**: 2025-09-29T07:07:53.143178
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
