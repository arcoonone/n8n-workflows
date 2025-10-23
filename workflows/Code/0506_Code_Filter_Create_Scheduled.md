# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 13 different services: stickyNote, filter, code, scheduleTrigger, merge. It contains 30 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0506_Code_Filter_Create_Scheduled.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: 定时触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Notion**
- **Slack**
- **Webflow**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Get simple page data** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: databasePage
2. **Get all page data** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: databasePage
3. **Take cover url** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
5. **Data transporter1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
6. **Get all blog posts1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
7. **Is sync checked?1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
8. **For each blog post1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **Create post1** (`webflow`)
   - This webflow node performs automated tasks as part of the workflow.
   - 操作: create
10. **Update slug on posts1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
11. **Slug uniqueness checker and differentiator1** (`code`)
   - Add a number to the slug if it's not unique
12. **Success message1** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
13. **Merge2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
14. **Compare by slug1** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
15. **Add slug to posts1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
16. **Get all collection posts1** (`webflow`)
   - This webflow node performs automated tasks as part of the workflow.
   - 操作: getAll
17. **Data transporter, Notion posts to sync1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
18. **Craft the rich text element1** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Turn blocks into HTML1** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Get blocks1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: block
21. **Update in "Blog Posts"** (`webflow`)
   - This webflow node performs automated tasks as part of the workflow.
   - 操作: update
22. **Add Webflow item id to Notion data** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Final Notion post data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
24. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.530720
- **更新时间**: 2025-09-29T07:07:42.530735
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
