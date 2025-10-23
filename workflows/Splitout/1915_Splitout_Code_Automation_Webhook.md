# [2/3] Set up medoids (2 types) for anomaly detection (crops dataset)

## 工作流概述

Automated workflow: [2/3] Set up medoids (2 types) for anomaly detection (crops dataset). This workflow integrates 8 different services: stickyNote, httpRequest, code, splitOut, merge. It contains 72 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1915_Splitout_Code_Automation_Webhook.json`
- **工作流名称**: [2/3] Set up medoids (2 types) for anomaly detection (crops dataset)
- **触发方式**: 手动触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 108 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Total Points in Collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Cluster Distance Matrix** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Scipy Sparse Matrix** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Set medoid id** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Get Medoid Vector** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Prepare for Searching Threshold** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Searching Score** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Threshold Score** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Set medoid threshold score** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Split Out1** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
12. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
13. **Textual (visual) crop descriptions** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Embed text** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Get Medoid by Text** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Set text medoid id** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Prepare for Searching Threshold1** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Threshold Score1** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Searching Text Medoid Score** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Medoids Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Text Medoids Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Qdrant cluster variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Info About Crop Clusters** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Crop Counts** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
26. **Set text medoid threshold score** (`httpRequest`)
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

- **创建时间**: 2025-09-29T07:07:54.630789
- **更新时间**: 2025-09-29T07:07:54.630897
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
