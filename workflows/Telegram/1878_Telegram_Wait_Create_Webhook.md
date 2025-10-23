# Auto-create and publish AI social videos with Telegram, GPT-4 and Blotato

## 工作流概述

Automated workflow: Auto-create and publish AI social videos with Telegram, GPT-4 and Blotato. This workflow integrates 11 different services: telegramTrigger, stickyNote, httpRequest, wait, telegram. It contains 90 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1878_Telegram_Wait_Create_Webhook.json`
- **工作流名称**: Auto-create and publish AI social videos with Telegram, GPT-4 and Blotato
- **触发方式**: 自动触发
- **节点数量**: 37 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **Http Request**
- **No Op**
- **Telegram**
- **Telegram Trigger**

## 工作流结构

- **功能节点**: 37 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 188 个连接

### 节点列表

#### 主要功能节点

1. **Upload Video to Blotato** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Post to Instagram** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Post to YouTube** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Post to TikTok** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Post to Facebook Page** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Post to Threads** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Post to Twitter (X)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Post to LinkedIn** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Post to Bluesky** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Post to Pinterest** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Trigger Telegram Prompt or Image** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
12. **Split Prompt or Image Input** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Condition Input Type (Image or Text)** (`if`)
   - This if node performs automated tasks as part of the workflow.
14. **Download Image from Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 资源: file
15. **Extract Image File URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Upload Image to Cloudinary** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Convert Image to Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Wait for Image-to-Video Rendering** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
19. **Get Image-Based Video URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Generate Video with blotato** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Wait for blotato Video Rendering** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
22. **Get blotato Video URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Merge Video Data (Image or Prompt)** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Generate Music with Piapi** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Wait for Music Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
26. **Get Music File URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Generate Script (GPT-4o-mini)** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
28. **Split Script** (`code`)
   - This code node performs automated tasks as part of the workflow.
29. **Merge Video + Music** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
30. **Wait for Fusion Completion** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
31. **Get Final Video URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
32. **Generate Social Caption (GPT-4)** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
33. **Generate SEO Title (GPT-4)** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
34. **Append Video Data to Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
35. **Send Final Video to Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
36. **Send Caption to Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendVideo
37. **Assign Platform IDs for Blotato** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:57.840337
- **更新时间**: 2025-09-29T07:07:57.840354
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
