# address validation

## 工作流概述

Automated workflow: address validation. This workflow integrates 9 different services: webhook, stickyNote, httpRequest, filter, wait. It contains 45 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1727_Wait_Splitout_Create_Webhook.json`
- **工作流名称**: address validation
- **触发方式**: Webhook触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 35 个连接

### 节点列表

#### 主要功能节点

1. **get order data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Split Out Order Data** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
3. **Set Address Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Check Address endereco api** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Split Out Corrected Address** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
6. **set new delivery address to billbee** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
8. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
9. **check if new address is not empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **set billbee tag** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **check if housenumer is not empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **check if addressline 2 contains number** (`if`)
   - This if node performs automated tasks as part of the workflow.
13. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
14. **set value of addressline2 as housenumber** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Filter Out PickUpShops** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
16. **check if addressline 2 contains number and letter** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **set billbee tag manual check** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **set value of addressline2 as housenumber number+letter** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **set billbee success** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **ConfigNode** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.501733
- **更新时间**: 2025-09-29T07:07:59.501752
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
