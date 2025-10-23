# Generate Instagram Content from Top Trends with AI Image Generation

## 工作流概述

Automated workflow: Generate Instagram Content from Top Trends with AI Image Generation. This workflow integrates 13 different services: stickyNote, httpRequest, facebookGraphApi, telegram, code. It contains 64 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1482_Telegram_Code_Create_Webhook.json`
- **工作流名称**: Generate Instagram Content from Top Trends with AI Image Generation
- **触发方式**: 定时触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Facebook Graph Api**
- **No Op**
- **Postgres**
- **Telegram**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 69 个连接

### 节点列表

#### 主要功能节点

1. **If media status is finished** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **If media status is finished1** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
4. **Telegram1** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
5. **Telegram2** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
6. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
7. **Schedule Trigger1** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
8. **Telegram Params** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Instagram params** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Rapid Api params** (`set`)
11. **filter the image content** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **get  top trends on instagram #blender3d** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **get top trends on instagram #isometric** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **merge the array content** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **Check Data on Database Is Exist** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: select
16. **If Data is Exist** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **insert data on db** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
18. **Analyze Image and give the content** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
19. **Analyze Content And Generate Instagram Caption** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
20. **Prepare data on Instagram** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
21. **Check Status Of Media Before Uploaded** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
22. **Publish Media on Instagram** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
23. **Check status of post ** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
24. **filter the image content-2** (`code`)
   - This code node performs automated tasks as part of the workflow.
25. **Replicate params** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Generate image on flux** (`httpRequest`)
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

- **创建时间**: 2025-09-29T07:07:57.232926
- **更新时间**: 2025-09-29T07:07:57.232936
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
