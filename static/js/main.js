// Main JavaScript for OpenUtau Project Generator

class ProjectGenerator {
    constructor() {
        this.currentProject = null;
        this.currentYamlContent = null;
        this.initializeEventListeners();
    }

    initializeEventListeners() {
        // Form submission
        const form = document.getElementById('generateForm');
        form.addEventListener('submit', (e) => this.handleFormSubmit(e));

        // Style selection
        const styleSelect = document.getElementById('style');
        styleSelect.addEventListener('change', (e) => this.handleStyleChange(e));

        // Modal controls
        const previewBtn = document.getElementById('previewBtn');
        const closeModal = document.getElementById('closeModal');
        const copyYamlBtn = document.getElementById('copyYamlBtn');

        if (previewBtn) previewBtn.addEventListener('click', () => this.showPreviewModal());
        if (closeModal) closeModal.addEventListener('click', () => this.hidePreviewModal());
        if (copyYamlBtn) copyYamlBtn.addEventListener('click', () => this.copyYamlToClipboard());

        // Download button
        const downloadBtn = document.getElementById('downloadBtn');
        if (downloadBtn) downloadBtn.addEventListener('click', () => this.downloadProject());

        // Generate new project button
        const generateNewBtn = document.getElementById('generateNewBtn');
        if (generateNewBtn) generateNewBtn.addEventListener('click', () => this.resetForm());

        // Modal click outside to close
        const previewModal = document.getElementById('previewModal');
        if (previewModal) {
            previewModal.addEventListener('click', (e) => {
                if (e.target === previewModal) {
                    this.hidePreviewModal();
                }
            });
        }

        // Escape key to close modal
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.hidePreviewModal();
            }
        });
    }

    handleStyleChange(e) {
        const customStyleGroup = document.getElementById('customStyleGroup');
        if (e.target.value === '自定义') {
            customStyleGroup.style.display = 'block';
            document.getElementById('customStyle').focus();
        } else {
            customStyleGroup.style.display = 'none';
        }
    }

    async handleFormSubmit(e) {
        e.preventDefault();

        const formData = this.getFormData();
        if (!this.validateFormData(formData)) {
            return;
        }

        this.showLoading();

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });

            const result = await response.json();

            if (result.success) {
                this.currentProject = result.project;
                this.currentYamlContent = result.yaml_content;
                this.showResult(result);
            } else {
                this.showError(result.error || '生成失败，请重试');
            }
        } catch (error) {
            console.error('Generation error:', error);
            this.showError('网络错误，请检查连接后重试');
        } finally {
            this.hideLoading();
        }
    }

    getFormData() {
        const style = document.getElementById('style').value;
        const customStyle = document.getElementById('customStyle').value;

        return {
            project_name: document.getElementById('projectName').value.trim(),
            lyrics: document.getElementById('lyrics').value.trim(),
            style: style === '自定义' ? customStyle.trim() : style
        };
    }

    validateFormData(data) {
        if (!data.lyrics) {
            this.showError('请输入歌词内容');
            document.getElementById('lyrics').focus();
            return false;
        }

        if (data.style === '自定义' && !document.getElementById('customStyle').value.trim()) {
            this.showError('请输入自定义风格描述');
            document.getElementById('customStyle').focus();
            return false;
        }

        return true;
    }

    showResult(result) {
        const resultContainer = document.getElementById('resultContainer');
        const projectInfo = document.getElementById('projectInfo');

        // 统计信息
        const noteCount = result.project.voice_parts[0]?.notes.length || 0;
        const duration = result.project.voice_parts[0]?.duration || 0;
        const durationMinutes = Math.round((duration / result.project.resolution / (result.project.bpm / 60)) * 100) / 100;

        projectInfo.innerHTML = `
            <h4><i class="fas fa-info-circle"></i> 项目信息</h4>
            <p><strong>项目名称:</strong> ${result.project.name}</p>
            <p><strong>歌词字数:</strong> ${this.getFormData().lyrics.replace(/\s/g, '').length} 字</p>
            <p><strong>音符数量:</strong> ${noteCount} 个</p>
            <p><strong>预计时长:</strong> ${durationMinutes} 分钟</p>
            <p><strong>BPM:</strong> ${result.project.bpm}</p>
            <p><strong>歌手:</strong> ${result.project.tracks[0]?.singer || 'yousaV1.61'}</p>
        `;

        // 隐藏表单，显示结果
        document.querySelector('.form-container').style.display = 'none';
        resultContainer.style.display = 'block';

        // 滚动到结果区域
        resultContainer.scrollIntoView({ behavior: 'smooth' });
    }

    showError(message) {
        // 移除现有的错误提示
        const existingAlert = document.querySelector('.alert-error');
        if (existingAlert) {
            existingAlert.remove();
        }

        // 创建错误提示
        const alert = document.createElement('div');
        alert.className = 'alert alert-error';
        alert.innerHTML = `<i class="fas fa-exclamation-circle"></i> ${message}`;

        // 插入到表单前面
        const formContainer = document.querySelector('.form-container');
        formContainer.insertBefore(alert, formContainer.firstChild);

        // 3秒后自动移除
        setTimeout(() => {
            if (alert.parentNode) {
                alert.remove();
            }
        }, 3000);
    }

    showLoading() {
        document.getElementById('loading').style.display = 'flex';
        const generateBtn = document.getElementById('generateBtn');
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> <span class="btn-text">生成中...</span>';
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
        const generateBtn = document.getElementById('generateBtn');
        generateBtn.disabled = false;
        generateBtn.innerHTML = '<i class="fas fa-wand-magic-sparkles"></i> <span class="btn-text">生成工程文件</span>';
    }

    showPreviewModal() {
        if (!this.currentYamlContent) {
            this.showError('没有可预览的内容');
            return;
        }

        const modal = document.getElementById('previewModal');
        const yamlPreview = document.getElementById('yamlPreview');

        yamlPreview.textContent = this.currentYamlContent;
        modal.style.display = 'flex';

        // 禁用背景滚动
        document.body.style.overflow = 'hidden';
    }

    hidePreviewModal() {
        const modal = document.getElementById('previewModal');
        modal.style.display = 'none';

        // 恢复背景滚动
        document.body.style.overflow = 'auto';
    }

    async copyYamlToClipboard() {
        if (!this.currentYamlContent) {
            return;
        }

        try {
            await navigator.clipboard.writeText(this.currentYamlContent);

            const copyBtn = document.getElementById('copyYamlBtn');
            const originalText = copyBtn.innerHTML;

            copyBtn.innerHTML = '<i class="fas fa-check"></i> 已复制';
            copyBtn.classList.add('btn-copied');

            setTimeout(() => {
                copyBtn.innerHTML = originalText;
                copyBtn.classList.remove('btn-copied');
            }, 2000);

        } catch (error) {
            console.error('Copy failed:', error);
            this.showError('复制失败，请手动选择文本复制');
        }
    }

    async downloadProject() {
        if (!this.currentYamlContent) {
            this.showError('没有可下载的内容');
            return;
        }

        const projectName = this.currentProject?.name || 'generated_project';
        const filename = `${projectName.replace(/[^\w\s-]/g, '').replace(/\s+/g, '_')}.ustx`;

        try {
            const response = await fetch('/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    yaml_content: this.currentYamlContent,
                    filename: filename
                })
            });

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.style.display = 'none';
                a.href = url;
                a.download = filename;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);

                // 显示成功提示
                this.showSuccessMessage('文件下载成功！');
            } else {
                throw new Error('下载请求失败');
            }
        } catch (error) {
            console.error('Download error:', error);
            this.showError('下载失败，请重试');
        }
    }

    showSuccessMessage(message) {
        // 移除现有的成功提示
        const existingAlert = document.querySelector('.alert-success');
        if (existingAlert) {
            existingAlert.remove();
        }

        // 创建成功提示
        const alert = document.createElement('div');
        alert.className = 'alert alert-success';
        alert.innerHTML = `<i class="fas fa-check-circle"></i> ${message}`;

        // 插入到结果容器前面
        const resultContainer = document.getElementById('resultContainer');
        resultContainer.insertBefore(alert, resultContainer.firstChild);

        // 3秒后自动移除
        setTimeout(() => {
            if (alert.parentNode) {
                alert.remove();
            }
        }, 3000);
    }

    resetForm() {
        // 显示表单，隐藏结果
        document.querySelector('.form-container').style.display = 'block';
        document.getElementById('resultContainer').style.display = 'none';

        // 清空当前项目数据
        this.currentProject = null;
        this.currentYamlContent = null;

        // 滚动到顶部
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // 聚焦到歌词输入框
        setTimeout(() => {
            document.getElementById('lyrics').focus();
        }, 500);
    }
}

// 初始化应用
document.addEventListener('DOMContentLoaded', () => {
    new ProjectGenerator();
});

// 工具函数
function formatDuration(ticks, resolution, bpm) {
    const seconds = (ticks / resolution) / (bpm / 60);
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = Math.floor(seconds % 60);
    return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`;
}
