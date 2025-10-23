# 💥AI Social Video Generator with GPT-4, Kling & Blotato —Auto-Post to Instagram, Facebook,, TikTok...

## 工作流概述

Automated workflow: 💥AI Social Video Generator with GPT-4, Kling & Blotato —Auto-Post to Instagram, Facebook,, TikTok, Twitter & Pinterest - vide. This workflow integrates 12 different services: telegramTrigger, stickyNote, httpRequest, wait, telegram. It contains 81 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1288_Telegram_Wait_Automation_Webhook.json`
- **工作流名称**: 💥AI Social Video Generator with GPT-4, Kling & Blotato —Auto-Post to Instagram, Facebook,, TikTok...
- **触发方式**: 自动触发
- **节点数量**: 33 个功能节点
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

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 162 个连接

### 节点列表

#### 主要功能节点

1. **Trigger: Telegram Prompt** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
2. **Extract Prompt & Caption** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Transform Prompt for Kling (GPT-4)** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
4. **OpenAI Model Bridge** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **Generate Video via Kling API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Wait for Video Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
7. **Get Generated Video URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Generate Voice-Over Script** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
9. **Convert Script to Audio (TTS)** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 资源: audio
10. **Upload Audio to Cloudinary** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Merge Audio + Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Wait for Audio/Video Fusion** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
13. **Get Video URL with Audio** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Wait Before Captioning** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
15. **Add Captions/Subtitles to Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Wait for Caption Render** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
17. **Get Final Video URL (Audio + Captions)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Generate Social Caption from Voiceover** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
19. **Generate YouTube-Style Title** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
20. **Save Video Metadata to Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
21. **Send Final Video to Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendVideo
22. **Send Caption Link via Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
23. **Assign Social Media IDs** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Upload Video to Blotato** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Post to Instagram** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Post to YouTube** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Post to TikTok** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
28. **Post to Facebook Page** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **Post to Threads** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
30. **Post to Twitter (X)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
31. **Post to LinkedIn** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
32. **Post to Bluesky** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
33. **Post to Pinterest** (`httpRequest`)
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

- **创建时间**: 2025-09-29T07:07:56.832883
- **更新时间**: 2025-09-29T07:07:56.832953
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
