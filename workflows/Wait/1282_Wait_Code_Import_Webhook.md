# AI-Powered Short-Form Video Generator with OpenAI, Flux, Kling, and ElevenLabs and upload to all ...

## 工作流概述

Automated workflow: AI-Powered Short-Form Video Generator with OpenAI, Flux, Kling, and ElevenLabs and upload to all social networks. This workflow integrates 15 different services: writeBinaryFile, stickyNote, httpRequest, wait, readBinaryFile. It contains 91 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1282_Wait_Code_Import_Webhook.json`
- **工作流名称**: AI-Powered Short-Form Video Generator with OpenAI, Flux, Kling, and ElevenLabs and upload to all ...
- **触发方式**: 定时触发
- **节点数量**: 43 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Sheets**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 43 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 131 个连接

### 节点列表

#### 主要功能节点

1. **Get image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Generate Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Image-to-Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Get Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **List Elements** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Wait 10min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
7. **Wait 3min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
8. **Wait 5min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
9. **Generate voice** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **List Elements1** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Fail check** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **Wait to retry** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
13. **Generate Image Prompts** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
14. **Calculate Token Usage** (`code`)
   - This code node performs automated tasks as part of the workflow.
15. **Check for failures** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Generate Video Captions** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
17. **Match captions with videos** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
18. **Generate Script** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
19. **Upload Voice Audio** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
20. **Set Access Permissions** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: share
21. **Pair Videos with Audio** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
22. **Render Final Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Notify me on Discord** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
24. **Once Per Day** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
25. **Load Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
26. **Create List** (`code`)
   - This code node performs automated tasks as part of the workflow.
27. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
28. **Get Final Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **Upload Final Video** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
30. **Get Raw File** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
31. **Set Permissions** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: share
32. **Update Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
33. **Set API Keys** (`set`)
   - SET BEFORE STARTING
34. **Validate list formatting** (`if`)
   - This if node performs automated tasks as part of the workflow.
35. **Get Audio from Video** (`noOp`)
   - Extract the audio from video for generate the description
   - 操作: transcribe
   - 资源: audio
36. **Generate Description for Videos  in Tiktok and Instagram** (`noOp`)
   - Request to OpenAi for generate description with the audio extracted from the video
37. **Upload Video and Description to Tiktok** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
38. **Upload Video and Description to Instagram** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
39. **Upload Video and Description to Youtube** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
40. **Upload Video and Description to Facebook** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
41. **Upload Video and Description to Linkedin** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
42. **Read Video from Google Drive** (`readBinaryFile`)
   - This readBinaryFile node performs automated tasks as part of the workflow.
43. **Write video** (`writeBinaryFile`)
   - This writeBinaryFile node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.097876
- **更新时间**: 2025-09-29T07:07:59.097942
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
