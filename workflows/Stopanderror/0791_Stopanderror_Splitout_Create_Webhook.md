# Youtube Workflow

## 工作流概述

Automated workflow: Youtube Workflow. This workflow integrates 10 different services: stickyNote, youTube, httpRequest, filter, scheduleTrigger. It contains 20 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0791_Stopanderror_Splitout_Create_Webhook.json`
- **工作流名称**: Youtube Workflow
- **触发方式**: 定时触发
- **节点数量**: 10 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **Http Request**
- **You Tube**

## 工作流结构

- **功能节点**: 10 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 16 个连接

### 节点列表

#### 主要功能节点

1. **Get video details** (`youTube`)
   - Make a call to the YouTube API so that we have the thumbnail for the email and the duration to filter out shorts.
   - 操作: get
   - 资源: video
2. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
3. **Filter out shorts** (`if`)
   - Sometime, some live broadcasts that are then posted as regular videos do not have a duration. That is why we check if `duration` is present in `contentDetails`.
4. **Get latest 15 videos of each channel** (`rssFeedRead`)
   - YouTube provides an RSS feed for each channel with the 15 latest videos.
We use this instead of the YouTube Data v3 API, as search requests cost a lot of "quota points" and would easily put us over the daily limit with just one workflow run.
5. **Get my subscriptions** (`httpRequest`)
   - Get subscriptions from YouTube Data v3 API
6. **Only keep channels with unwatched videos** (`filter`)
   - It's not a perfect indicator for new videos but helps reduce the amount of channels to process.
7. **Keep only videos published since last run** (`filter`)
   - We dynamically figure out the last run's execution time through the settings of the "Schedule Trigger" node.
8. **Send an email for each new video** (`emailSend`)
   - The expression in the HTML for the thumbnail simply selects the last element of the thumbnails array so that we get the best possible resolution thumbnail available.
9. **Split out subscriptions to process individually** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Filter out channels** (`filter`)
   - Optional step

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

- **创建时间**: 2025-09-29T07:07:55.383329
- **更新时间**: 2025-09-29T07:07:55.383354
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
