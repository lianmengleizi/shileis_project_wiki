from django.db import models

# 1. 项目表（按时间归档所有项目）
class Project(models.Model):
    # 项目名称
    name = models.CharField(max_length=100, verbose_name="项目名称")
    # 项目描述
    desc = models.TextField(blank=True, null=True, verbose_name="项目描述")
    # 项目状态
    status_choices = (
        ('未开始', '未开始'),
        ('进行中', '进行中'),
        ('已完成', '已完成'),
        ('暂停', '暂停'),
    )
    status = models.CharField(max_length=20, choices=status_choices, default='进行中', verbose_name="项目状态")
    # 时间
    start_time = models.DateField(verbose_name="开始时间")
    end_time = models.DateField(blank=True, null=True, verbose_name="预计结束时间")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "项目管理"
        verbose_name_plural = verbose_name
        ordering = ['-create_time']

    def __str__(self):
        return self.name


# 2. 项目文档归档表
class ProjectDoc(models.Model):
    # 关联所属项目
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='docs', verbose_name="所属项目")
    # 文档名
    title = models.CharField(max_length=100, verbose_name="文档名称")
    # 文档文件
    doc_file = models.FileField(upload_to='docs/', verbose_name="上传文档")
    # 文档分类
    category = models.CharField(max_length=50, blank=True, null=True, verbose_name="文档分类")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="上传时间")

    class Meta:
        verbose_name = "文档归档"
        verbose_name_plural = verbose_name
        ordering = ['-create_time']

    def __str__(self):
        return self.title


# 3. 项目进度节点表
class ProjectProgress(models.Model):
    # 关联项目
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='progress', verbose_name="所属项目")
    # 节点名称
    name = models.CharField(max_length=100, verbose_name="节点名称")
    # 节点描述
    desc = models.TextField(blank=True, null=True, verbose_name="节点说明")
    # 状态
    status_choices = (
        ('未开始', '未开始'),
        ('进行中', '进行中'),
        ('已完成', '已完成'),
        ('延期', '延期'),
    )
    status = models.CharField(max_length=20, choices=status_choices, default='未开始', verbose_name="节点状态")
    plan_time = models.DateField(verbose_name="计划完成时间")
    real_time = models.DateField(blank=True, null=True, verbose_name="实际完成时间")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "项目进度"
        verbose_name_plural = verbose_name
        ordering = ['plan_time']

    def __str__(self):
        return self.name