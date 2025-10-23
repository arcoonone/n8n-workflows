# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 11 different services: telegramTrigger, stickyNote, telegram, code, googleDrive. It contains 51 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0789_Telegram_Code_Create_Triggered.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: 自动触发
- **节点数量**: 32 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 32 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **Telegram Trigger** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
2. **Check State** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
3. **Clear State** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **addGPS** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
5. **Welcome Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
6. **Command?** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Store GPS Location** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **addGPS result** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
9. **addShipmentNumber** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
10. **Shipment Number** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **addShipmentNumber result** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
12. **Store Shipment** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Store GPS** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Load Workspace Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
15. **waitingShipmentNumber** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **waitingGPS** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Instructions** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
18. **waitingPhoto** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Waiting Conditions** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **addPhoto result** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
21. **sendPhoto** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
22. **Upload Picture** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
23. **Save Public Image Link** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Confirmation Driver** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
25. **Distribution Team Confirmation** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
26. **Extract FileName** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Store fileName** (`code`)
   - This code node performs automated tasks as part of the workflow.
28. **Get Picture** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 资源: file
29. **Share Picture** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: share
30. **Initiate Workflow Data** (`code`)
   - You only need to run the initialization step once per workflow, regardless of the number of Telegram chat IDs. The initialization creates the telegramStates object within the global static data of the workflow. Once that object exists, the workflow will use it to store the state for any chat ID.
31. **Switch Command** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
32. **Load Delivery Information** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append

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

- **创建时间**: 2025-09-29T07:07:56.347168
- **更新时间**: 2025-09-29T07:07:56.347183
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
