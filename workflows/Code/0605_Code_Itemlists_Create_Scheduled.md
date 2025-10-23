# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 12 different services: stickyNote, filter, itemLists, code, scheduleTrigger. It contains 42 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0605_Code_Itemlists_Create_Scheduled.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: 定时触发, 定时触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **N8N**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **Move Binary Data** (`moveBinaryData`)
   - This moveBinaryData node performs automated tasks as part of the workflow.
2. **IGNORE FILES** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
3. **Create n8n_backups** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: folder
4. **Create n8n_old** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: folder
5. **GET CURRENT FOLDER** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
6. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **If n8n_old** (`if`)
   - This if node performs automated tasks as part of the workflow.
8. **If1 n8n_backups** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **GET CURRENT FOLDER CREATES** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
10. **Merge mensage** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
11. **GET CURRENT BACKUPS1** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
12. **MOVE INTO OLD FOLDER** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: move
13. **UPLOAD WORKFLOWS** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
14. **Item Lists** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
15. **Split In Batches2** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
16. **Split In Batches** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
17. **n8n** (`n8n`)
   - This n8n node performs automated tasks as part of the workflow.
18. **LIST OLD BACKUPS** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
19. **DELETE OLD BACKUP** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: deleteFile
20. **Item Lists old** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
21. **Split In Batches old** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
22. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
23. **Schedule Trigger1** (`scheduleTrigger`)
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

- **创建时间**: 2025-09-29T07:07:42.611039
- **更新时间**: 2025-09-29T07:07:42.611052
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
