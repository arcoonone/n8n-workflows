# google drive to instagram, tiktok and youtube

## 工作流概述

Automated workflow: google drive to instagram, tiktok and youtube. This workflow integrates 11 different services: writeBinaryFile, stickyNote, httpRequest, googleDriveTrigger, telegram. It contains 27 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1237_Error_Telegram_Automation_Webhook.json`
- **工作流名称**: google drive to instagram, tiktok and youtube
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 13 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Drive Trigger**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 13 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 33 个连接

### 节点列表

#### 主要功能节点

1. **Google Drive Trigger** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.
2. **Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
3. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
4. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Get Audio from Video** (`noOp`)
   - Extract the audio from video for generate the description
   - 操作: transcribe
   - 资源: audio
6. **Read video from Google Drive** (`writeBinaryFile`)
   - This writeBinaryFile node performs automated tasks as part of the workflow.
7. **Generate Description for Videos  in Tiktok and Instagram** (`noOp`)
   - Request to OpenAi for generate description with the audio extracted from the video
8. **Read Video from Google Drive** (`readBinaryFile`)
   - This readBinaryFile node performs automated tasks as part of the workflow.
9. **Read Video from Google Drive2** (`readBinaryFile`)
   - This readBinaryFile node performs automated tasks as part of the workflow.
10. **Upload Video and Description to Tiktok** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
11. **Upload Video and Description to Instagram** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)
12. **Read Video from Google Drive3** (`readBinaryFile`)
   - This readBinaryFile node performs automated tasks as part of the workflow.
13. **Upload Video and Description to Youtube** (`httpRequest`)
   - Generate in upload-post.com the token and add to the credentials in the header-> Authorization: Apikey (token here)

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

- **创建时间**: 2025-09-29T07:07:44.468758
- **更新时间**: 2025-09-29T07:07:44.468775
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
