# 🎦💌Advanced YouTube RSS Feed Buddy for Your Favorite Channels

## 工作流概述

Automated workflow: 🎦💌Advanced YouTube RSS Feed Buddy for Your Favorite Channels. This workflow integrates 17 different services: stickyNote, httpRequest, formTrigger, filter, telegram. It contains 46 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1982_Telegram_Splitout_Automation_Scheduled.json`
- **工作流名称**: 🎦💌Advanced YouTube RSS Feed Buddy for Your Favorite Channels
- **触发方式**: 自动触发, 定时触发, 手动触发
- **节点数量**: 29 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 29 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 12 个连接

### 节点列表

#### 主要功能节点

1. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
2. **Create RSS Feed URLs1** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Get Channel Ids** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Create YouTube API URL** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Get YouTube Video Details** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Workflow Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
8. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
9. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
10. **Default YouTube Channel Ids** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **YouTube Channel Ids** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **RSS Read  - Max 15 Latest Videos per Channel** (`rssFeedRead`)
   - This rssFeedRead node performs automated tasks as part of the workflow.
13. **Label New Videos** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Get New Videos** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
15. **Prepare For Telegram Message** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **One List Object** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
17. **Prepare YouTube Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Create List of Channel Ids** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
19. **Every Day** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
20. **Multiple Emails** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
21. **Single Email** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
22. **Create Email per Video** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
23. **Create One Email for All Videos** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
24. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendPhoto
25. **Create RSS Feed URLs** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **RSS Read  - Max 15 Latest Videos per Channel1** (`rssFeedRead`)
   - This rssFeedRead node performs automated tasks as part of the workflow.
27. **Create List of Channel Ids1** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
28. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
29. **YouTube Channel Ids1** (`set`)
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

- **创建时间**: 2025-09-29T07:07:57.923526
- **更新时间**: 2025-09-29T07:07:57.923541
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
