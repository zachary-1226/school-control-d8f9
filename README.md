# 校园枢纽服务 (School Nexus)

这是一个专为个人业务定制的高效校园综合管理与教务控制服务系统。

## 运行指南

1. 安装依赖环境：
   ```bash
   pip install -r requirements.txt
   ```

2. 运行数据库迁移：
   ```bash
   python school_nexus.py migrate
   ```

3. 创建超级管理员：
   ```bash
   python school_nexus.py createsuperuser
   ```

4. 启动本地开发服务：
   ```bash
   python school_nexus.py runserver
   ```
