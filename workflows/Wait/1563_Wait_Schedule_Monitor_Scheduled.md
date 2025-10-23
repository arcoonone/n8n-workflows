# PG&E Daily Cost Tracker

## 工作流概述

Automated workflow: PG&E Daily Cost Tracker. This workflow integrates 6 different services: stickyNote, wait, scheduleTrigger, set, airtop. It contains 15 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1563_Wait_Schedule_Monitor_Scheduled.json`
- **工作流名称**: PG&E Daily Cost Tracker
- **触发方式**: 定时触发
- **节点数量**: 14 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 14 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **Type password** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 操作: type
   - 资源: interaction
3. **Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Go to "Energy Costs"** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 资源: interaction
5. **Go to "Electricity and Gas"** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 资源: interaction
6. **Extract Costs** (`airtop`)
   - Some PG&E accounts have a "Combined" view for gas and electricity
   - 操作: query
   - 资源: extraction
7. **Go to "Energy Usage Details"** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 资源: interaction
8. **Wait 5 secs** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
9. **Close modal (if any)** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 资源: interaction
10. **Create session** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
11. **Create browser window** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 资源: window
12. **Type username** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 操作: type
   - 资源: interaction
13. **Send email** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
14. **End session** (`airtop`)
   - This airtop node performs automated tasks as part of the workflow.
   - 操作: terminate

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

- **创建时间**: 2025-09-29T07:07:59.410950
- **更新时间**: 2025-09-29T07:07:59.410963
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
