# Youtube_Automation

## 工作流概述

Automated workflow: Youtube_Automation. This workflow integrates 15 different services: stickyNote, youTube, httpRequest, wait, code. It contains 38 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `2000_Wait_Code_Automate_Webhook.json`
- **工作流名称**: Youtube_Automation
- **触发方式**: 手动触发, 定时触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**
- **You Tube**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 12 个连接

### 节点列表

#### 主要功能节点

1. **Fetch Latest Videos** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 资源: video
2. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
3. **YT Title** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
4. **Create Description** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
5. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
6. **2.5FlashPrev** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
7. **YT Tags** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
8. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
9. **gettitle** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: video
10. **Set Publish Date** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: video
11. **Every Day** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
12. **Get Videos to reschedule** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 资源: video
13. **Get video Ids seperated** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Loop over Video IDs** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
15. **Get Video Data** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: video
16. **Return Private Videos** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Wait 1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
18. **Loop over All Videos not Published** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
19. **get video id** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Remove Duplicates from previous Runs** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
   - 操作: removeItemsSeenInPreviousExecutions
21. **new video?** (`if`)
   - This if node performs automated tasks as part of the workflow.
22. **getLatestVideoID** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: video
23. **Get Transcript** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **Adjust Transcript Format** (`code`)
   - This code node performs automated tasks as part of the workflow.
25. **Update Video's Metadata** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: video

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

- **创建时间**: 2025-09-29T07:07:59.923873
- **更新时间**: 2025-09-29T07:07:59.923893
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
