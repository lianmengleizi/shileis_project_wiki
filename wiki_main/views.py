from django.shortcuts import render
from .models import Project, ProjectDoc, ProjectProgress

# 首页
def index(request):
    # 取前8个进行中项目，放首页展示
    project_list = Project.objects.filter(status="进行中").order_by('-create_time')[:8]
    return render(request, 'index.html', {'project_list': project_list})

# 项目列表页
def project_list(request):
    all_project = Project.objects.all().order_by('-create_time')
    return render(request, 'project_list.html', {'all_project': all_project})

def project_detail(request, pk):
    project = Project.objects.get(id=pk)
    progress_list = project.progress.all().order_by('plan_time')
    doc_list = project.docs.all().order_by('-create_time')

    return render(request, 'project_detail.html',{
        'project': project,
        'progress_list': progress_list,
        'doc_list': doc_list
    })

def search(request):
    q = request.GET.get('q','')
    project_result = []
    doc_result = []
    if q:
        # 模糊匹配项目名称、项目描述
        project_result = Project.objects.filter(name__icontains=q) | Project.objects.filter(desc__icontains=q)
        # 模糊匹配文档名称
        doc_result = ProjectDoc.objects.filter(title__icontains=q)
    return render(request, 'search.html', {
        'q':q,
        'project_result':project_result,
        'doc_result':doc_result
    })