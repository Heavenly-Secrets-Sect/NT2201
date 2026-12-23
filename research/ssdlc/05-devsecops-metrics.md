# 05 – DevSecOps, tích hợp SSDLC vào Agile/CI-CD và đo lường

> Môn: An toàn ứng dụng và hệ thống – NT2201 (cao học UIT)
> Tài liệu chuyên sâu cho mục 4 và 5 của [Lý thuyết SSDLC](../ssdlc-theory.md).
> Thời điểm kiểm chứng: **12/2026**. Phiên bản tool/action, commit SHA và số liệu bên dưới được tra cứu trực tiếp từ GitHub API và trang chính thức tại thời điểm này. Mục nào chưa kiểm chứng được sẽ ghi rõ **(chưa xác minh)**.

---

## 1. DevSecOps: lịch sử và định nghĩa

### 1.1. Nguồn gốc thuật ngữ
- Năm 2012, Neil MacDonald (Gartner) viết blog *"DevOps Needs to Become DevOpsSec"*. Ông cùng Cameron Haight được ghi nhận là những người đưa ra khái niệm này. Cùng năm có báo cáo Gartner *"DevOpsSec: Creating the Agile Triangle"* (theo SiliconANGLE, 04/2012). Lưu ý: các nguồn này là nguồn thứ cấp, chúng tôi **chưa đọc được bản gốc** của blog Gartner nên chưa xác minh ngày chính xác.
  Nguồn: [SC World](https://www.scworld.com/perspective/devsecops-needs-less-hype-more-adoption-in-2018), [SiliconANGLE 04/04/2012](https://siliconangle.com/2012/04/04/3-hot-themes-in-devops-this-week/).
- Cùng hướng tiếp cận còn có các tên gọi *SecDevOps*, *DevOpsSec* và *Rugged DevOps* ([O'Reilly – DevOpsSec](https://www.oreilly.com/learning/devopssec-securing-software-through-continuous-delivery)).

### 1.2. Các tài liệu định nghĩa chính thức

| Tài liệu | Cơ quan | Phiên bản / ngày (đã xác minh) | Nội dung chính |
|---|---|---|---|
| **NIST SP 800-204C** – *Implementation of DevSecOps for a Microservices-based Application with Service Mesh* | NIST (tác giả R. Chandramouli) | Bản draft 29/09/2021, **bản final 08/03/2022**, DOI 10.6028/NIST.SP.800-204C | Áp dụng các "DevSecOps primitives" cho ứng dụng cloud-native gồm microservices và service mesh (Istio). Tài liệu chia ra 5 loại code: application code, application services code (service mesh), infrastructure as code, policy as code và observability as code. Mỗi loại có một pipeline CI/CD riêng. |
| **DoD Enterprise DevSecOps Reference Design** | DoD CIO | v1.0 (2019); bản *CNCF Kubernetes* v2.0 ra **03/2021**, v2.1 ra **09/2021**. Các bộ tài liệu đi kèm (Fundamentals, Strategy Guide, Pathway, Reference Design AWS Managed Services, Multi-Cluster Kubernetes) được cập nhật vào 10/2021 trở đi | Định nghĩa "software factory", vòng lặp DevSecOps (Plan → Develop → Build → Test → Release/Deliver → Deploy → Operate → Monitor → Feedback; tên và số pha chính xác **chưa xác minh**), container hardening, sidecar container security stack. Change log ghi tài liệu tự hết hạn sau 1 năm nếu không được sửa đổi. |
| **OWASP DevSecOps Guideline** | OWASP (leader: Ali Yazdani) | Incubator Project, không đánh số phiên bản | Các bước trong pipeline gồm: secret scanning, SCA, SAST, IaC scanning, supply-chain (SBOM, ký artifact, provenance, bảo vệ CI/CD), IAST, API security, DAST, CNAPP, infrastructure scanning, compliance, AI/LLM security. Bước khởi đầu được khuyến nghị là OWASP Proactive Controls và SAMM. |

Nguồn: [NIST CSRC – SP 800-204C](https://csrc.nist.gov/pubs/sp/800/204/c/final), [NIST news 08/03/2022](https://www.nist.gov/news-events/news/2022/03/nist-publishes-sp-800-204c-implementation-devsecops-microservices-based), [DoD Reference Design v1.0](https://dodcio.defense.gov/Portals/0/Documents/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20v1.0_Public%20Release.pdf), [DoD CNCF Kubernetes RD](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20-%20CNCF%20Kubernetes%20w-DD1910_cleared_20211022.pdf), [DoD DevSecOps Change Log](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Change%20Log_DoD-CIO.pdf), [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/).

> Ghi chú: danh sách pha trong vòng lặp DoD được trích theo hiểu biết chung về bộ tài liệu *DoD Enterprise DevSecOps Fundamentals*. Chúng tôi **chưa đối chiếu từng tên pha** với bản PDF. Bìa bản v1.0 ghi "Version 1.0, 12 August 2019" (được phép công bố công khai khoảng 09/2019).

### 1.3. Định nghĩa làm việc
**DevSecOps** là cách tổ chức phát triển phần mềm trong đó trách nhiệm bảo mật được chia sẻ giữa Dev, Sec và Ops. Các kiểm soát bảo mật được **tự động hóa và đặt ngay trong pipeline CI/CD** (shift-left), đồng thời tiếp tục được giám sát khi phần mềm vận hành (shift-right). Trong DevSecOps, chính sách bảo mật được viết thành code (*policy as code*) và kiểm tra tự động ở mỗi lần thay đổi.

So với SSDLC "cổ điển", DevSecOps không thêm giai đoạn mới. Nó thay đổi **tần suất** (mỗi commit hoặc PR thay vì mỗi release), **cơ chế** (tự động thay vì thủ công) và **quyền sở hữu** (đội phát triển tự chịu trách nhiệm, đội bảo mật đóng vai trò hỗ trợ).

---

## 2. Pipeline DevSecOps mẫu (GitHub Actions)

### 2.1. Ánh xạ kiểm soát theo pha

| Pha | Kiểm soát | Tool trong ví dụ | Chặn merge/deploy? |
|---|---|---|---|
| Pre-commit / PR | Secret scanning | gitleaks | Có |
| PR | SAST | Semgrep CE, CodeQL | Có (High/Critical mới) |
| PR | SCA (dependency mới) | `actions/dependency-review-action`, Dependabot | Có (≥ high) |
| PR | IaC scan | Checkov | Có / soft-fail lúc đầu |
| Build | Container image scan | Trivy | Có (CRITICAL,HIGH có bản vá) |
| Build/Release | SBOM | Syft (`anchore/sbom-action`) | Không (tạo artifact) |
| Release | Ký image + attest SBOM | cosign (keyless, OIDC) | Có (deploy phải verify chữ ký) |
| Staging | DAST | ZAP baseline | Cảnh báo, chỉ chặn với rule đã tinh chỉnh |
| Deploy | Admission policy | Kyverno / OPA Gatekeeper | Có |

### 2.2. Phiên bản và commit SHA đã kiểm chứng (12/2026)

| Action | Tag mới nhất | Commit SHA |
|---|---|---|
| `actions/checkout` | v7.0.1 | `3d3c42e5aac5ba805825da76410c181273ba90b1` |
| `gitleaks/gitleaks-action` | v3.0.0 | `e0c47f4f8be36e29cdc102c57e68cb5cbf0e8d1e` |
| `github/codeql-action` (init/analyze/upload-sarif) | v4.39.7 | `536ab0cf61cdc964bbc218ac93b5274e7c297b2c` |
| `actions/dependency-review-action` | v5.0.1 | `bbc44d14a204704ccc493733616cd1e93a0321ec` |
| `bridgecrewio/checkov-action` | v12.3151.0 | `172e92467db810283fc976574dcdd08a704bc432` |
| `docker/build-push-action` | v7.4.0 | `c3c9e263c25d99ce0380d002d59b67737d91b0dc` |
| `docker/login-action` | v4.8.0 | `8aa5831fb8d48d8f76594c7ddde61ae58019f550` |
| `aquasecurity/trivy-action` | v0.36.0 | `ed142fd0673e97e23eac54620cfb913e5ce36c25` |
| `anchore/sbom-action` | v0.24.4 | `dfcb83b97731532d72be422cbc51ee64adb6fd56` |
| `sigstore/cosign-installer` | v4.1.4 | `881c63bd87e38389154debd8331404ce7ca8a3ab` |
| `zaproxy/action-baseline` | v0.15.0 | `de8ad967d3548d44ef623df22cf95c3b0baf8b25` |

Các SHA trên được lấy bằng `gh api repos/<owner>/<repo>/commits/<tag>`. **Trước khi dùng, hãy tra lại SHA**, vì các tag này sẽ còn được cập nhật. Có thể dùng Dependabot (ecosystem `github-actions`) hoặc Renovate để tự động nâng phiên bản mà vẫn giữ cách pin bằng SHA.

Một số lưu ý từ README chính thức:
- `gitleaks-action` từ v2 trở đi dùng license riêng, không còn MIT. Repo thuộc **organization** phải có biến `GITLEAKS_LICENSE` (license miễn phí, đăng ký tại gitleaks.io); repo cá nhân thì không cần. v3 chuyển runtime từ Node 20 lên Node 24. Theo README, GitHub gỡ Node 20 khỏi hosted runner vào 16/09/2026.
- `codeql-action`: v4 là bản mới nhất, v3 vẫn được liệt kê nhưng gắn với GHES cũ.
- `trivy-action`: sau sự cố 03/2026 (xem 2.4), tag được phát hành lại với tiền tố `v` (ví dụ `v0.34.0`).
- Trong `dependency-review-action`, tùy chọn `deny-licenses` đã bị đánh dấu deprecated. Nên dùng `allow-licenses`.

### 2.3. File workflow mẫu

```yaml
# .github/workflows/devsecops.yml
name: devsecops
on:
  pull_request:
  push:
    branches: [main]

# Nguyên tắc least privilege: mặc định chỉ đọc, job nào cần quyền gì thì cấp riêng
permissions:
  contents: read

jobs:
  secrets:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          fetch-depth: 0            # quét toàn bộ lịch sử commit
          persist-credentials: false
      - uses: gitleaks/gitleaks-action@e0c47f4f8be36e29cdc102c57e68cb5cbf0e8d1e # v3.0.0
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          GITLEAKS_LICENSE: ${{ secrets.GITLEAKS_LICENSE }} # chỉ bắt buộc với organization

  sast-semgrep:
    runs-on: ubuntu-24.04
    container:
      image: semgrep/semgrep      # nên pin theo digest: semgrep/semgrep@sha256:...
    permissions:
      contents: read
      security-events: write      # để upload SARIF lên tab Security
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: { persist-credentials: false }
      - run: semgrep scan --config auto --sarif --output semgrep.sarif
      - uses: github/codeql-action/upload-sarif@536ab0cf61cdc964bbc218ac93b5274e7c297b2c # v4.39.7
        if: always()
        with: { sarif_file: semgrep.sarif, category: semgrep }

  sast-codeql:
    runs-on: ubuntu-24.04
    permissions:
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: { persist-credentials: false }
      - uses: github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c # v4.39.7
        with:
          languages: javascript-typescript
          queries: security-extended
      - uses: github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c # v4.39.7

  sca-and-iac:
    runs-on: ubuntu-24.04
    permissions:
      contents: read
      security-events: write
      pull-requests: write        # cần cho comment-summary-in-pr (mặc định 'never')
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: { persist-credentials: false }
      - name: Dependency review (chỉ chạy trên PR)
        if: github.event_name == 'pull_request'
        uses: actions/dependency-review-action@bbc44d14a204704ccc493733616cd1e93a0321ec # v5.0.1
        with:
          fail-on-severity: high
          allow-licenses: MIT, Apache-2.0, BSD-3-Clause
          comment-summary-in-pr: on-failure
      - name: Checkov IaC scan
        uses: bridgecrewio/checkov-action@172e92467db810283fc976574dcdd08a704bc432 # v12.3151.0
        with:
          directory: infra/
          framework: terraform,kubernetes,dockerfile
          output_format: cli,sarif
          output_file_path: console,checkov.sarif
          soft_fail: true         # giai đoạn đầu chỉ cảnh báo, sau khi tinh chỉnh thì bỏ dòng này
      - uses: github/codeql-action/upload-sarif@536ab0cf61cdc964bbc218ac93b5274e7c297b2c # v4.39.7
        if: success() || failure()
        with: { sarif_file: checkov.sarif, category: checkov }

  build-scan-sign:
    needs: [secrets, sast-semgrep, sast-codeql, sca-and-iac]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-24.04
    permissions:
      contents: read
      packages: write             # push lên ghcr.io
      id-token: write             # OIDC token để cosign ký keyless (Sigstore Fulcio/Rekor)
      security-events: write
    env:
      IMAGE: ghcr.io/${{ github.repository }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: { persist-credentials: false }
      - uses: docker/login-action@8aa5831fb8d48d8f76594c7ddde61ae58019f550 # v4.8.0
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - id: build
        uses: docker/build-push-action@c3c9e263c25d99ce0380d002d59b67737d91b0dc # v7.4.0
        with:
          push: true
          tags: ${{ env.IMAGE }}:${{ github.sha }}
      - name: Trivy image scan (quality gate)
        uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25 # v0.36.0
        with:
          image-ref: ${{ env.IMAGE }}@${{ steps.build.outputs.digest }}
          format: sarif
          output: trivy.sarif
          severity: CRITICAL,HIGH
          ignore-unfixed: true    # bỏ qua lỗ hổng chưa có bản vá để giảm nhiễu
          exit-code: '1'          # gặp lỗ hổng thì build fail
      - uses: github/codeql-action/upload-sarif@536ab0cf61cdc964bbc218ac93b5274e7c297b2c # v4.39.7
        if: always()
        with: { sarif_file: trivy.sarif, category: trivy }
      - name: SBOM (Syft)
        uses: anchore/sbom-action@dfcb83b97731532d72be422cbc51ee64adb6fd56 # v0.24.4
        with:
          image: ${{ env.IMAGE }}@${{ steps.build.outputs.digest }}
          format: spdx-json
          output-file: sbom.spdx.json
      - uses: sigstore/cosign-installer@881c63bd87e38389154debd8331404ce7ca8a3ab # v4.1.4
      - name: Ký image và gắn SBOM attestation (keyless)
        env:
          REF: ${{ env.IMAGE }}@${{ steps.build.outputs.digest }}  # truyền qua env để tránh script injection
        run: |
          cosign sign --yes "$REF"
          cosign attest --yes --type spdxjson --predicate sbom.spdx.json "$REF"

  dast-baseline:
    needs: build-scan-sign
    runs-on: ubuntu-24.04
    permissions:
      contents: read
      issues: write               # action-baseline mặc định tạo/cập nhật issue
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: { persist-credentials: false }
      - uses: zaproxy/action-baseline@de8ad967d3548d44ef623df22cf95c3b0baf8b25 # v0.15.0
        with:
          target: https://staging.example.com
          rules_file_name: .zap/rules.tsv   # cấu hình IGNORE/WARN/FAIL cho từng rule ID
          cmd_options: '-a'
          fail_action: true
```

Ghi chú về độ tin cậy của ví dụ:
- Tên action, tên input (`image-ref`, `severity`, `ignore-unfixed`, `exit-code`, `format`, `output`; `output_format`, `output_file_path`, `soft_fail`, `framework`, `directory`; `target`, `rules_file_name`, `cmd_options`, `fail_action`; `image`, `format`, `output-file`; `fail-on-severity`, `allow-licenses`, `comment-summary-in-pr`) và các quyền `id-token: write`, `security-events: write` đều được đối chiếu với README chính thức của từng action.
- Lệnh `cosign sign --yes <image>@<digest>` theo chế độ keyless lấy từ README của `cosign-installer`. Cú pháp `cosign attest --type spdxjson --predicate` lấy theo tài liệu cosign nhưng **chưa chạy thử** trong tài liệu này.
- Lệnh `semgrep scan --config auto --sarif --output` là cú pháp CLI của Semgrep CE. Trang tài liệu Semgrep không mở được lúc kiểm chứng nên mục này ghi **(chưa xác minh trực tiếp trên docs)**. Nếu dùng Semgrep AppSec Platform thì thay bằng `semgrep ci` cùng biến `SEMGREP_APP_TOKEN`.
- Workflow chưa được chạy thật. Đây là ví dụ minh họa cho mục đích học tập.

### 2.4. Bảo mật chính pipeline: bài học tj-actions (2025) và trivy-action (2026)

**tj-actions/changed-files – CVE-2025-30066.** Ngày 14–15/03/2025, kẻ tấn công sửa các version tag v1 đến v45.0.7 của action này cho trỏ tới commit độc hại `0e58ed8`. Commit đó in secret của CI/CD ra workflow log, và vì nhiều repo để log ở chế độ public nên secret bị lộ. Action được hơn 23.000 repository sử dụng. CISA phát cảnh báo ngày 18/03/2025 và đưa CVE này vào danh mục KEV. Bản vá là v46 trở lên.
Nguồn: [NVD CVE-2025-30066](https://nvd.nist.gov/vuln/detail/CVE-2025-30066), [CISA alert 18/03/2025](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066), [StepSecurity](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised).

**aquasecurity/trivy-action – CVE-2026-33634 / GHSA-69fq-xp46-6x23 (Critical).** Ngày 19/03/2026, kẻ tấn công dùng credential bị đánh cắp để force-push **76/77 version tag** của `trivy-action` (từ 0.0.1 đến 0.34.2) sang malware đánh cắp credential. Thời gian bị phơi nhiễm khoảng 12 giờ, từ khoảng 17:43 UTC ngày 19/03 đến 05:40 UTC ngày 20/03. Cả 7 tag của `setup-trivy` và bản phát hành Trivy v0.69.4 (binary và image) cũng bị ảnh hưởng; trong một đợt riêng ngày 22/03/2026, image Docker Hub v0.69.5 và v0.69.6 độc hại cũng bị đẩy lên. Tag duy nhất an toàn là 0.35.0, nhờ được bảo vệ bởi **immutable releases**. Đây là ví dụ rất rõ cho thấy **chính công cụ bảo mật cũng có thể trở thành vector tấn công chuỗi cung ứng**.
Nguồn: [GHSA-69fq-xp46-6x23](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23).

**Bài học rút ra cho pipeline:**
1. **Pin action bằng full-length commit SHA** (40 ký tự) và ghi tag ở comment bên cạnh. Tag là con trỏ có thể bị di chuyển (mutable), còn commit SHA thì không. Từ 15/08/2025, policy "allowed actions" của GitHub cho phép admin **bắt buộc pin SHA** và **chặn** từng action cụ thể bằng tiền tố `!` ([GitHub changelog 15/08/2025](https://github.blog/changelog/2025-08-15-github-actions-policy-now-supports-blocking-and-sha-pinning-actions/), [GitHub Docs – Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)).
2. **Immutable releases** đã GA từ 28/10/2025. Khi bật, tag của release không thể bị xóa hoặc di chuyển, và release có attestation được ký ([GitHub changelog](https://github.blog/changelog/2025-10-28-immutable-releases-are-now-generally-available/)).
3. Đặt `permissions:` tối thiểu ở cấp workflow, dùng `persist-credentials: false` cho checkout, và dùng OIDC thay cho secret tồn tại lâu dài (long-lived).
4. Không đưa trực tiếp `${{ github.event.* }}` vào `run:`. Hãy truyền qua `env:` để tránh script injection ([GitHub Docs – Secure use](https://docs.github.com/en/actions/reference/security/secure-use)).
5. Bật Dependabot cho ecosystem `github-actions`. Có thể bổ sung OpenSSF Scorecard (`ossf/scorecard-action`, v2.6.0) để kiểm tra mục "Pinned-Dependencies", và `step-security/harden-runner` (v2.24.1) để giám sát egress của runner. StepSecurity là bên đầu tiên phát hiện vụ tj-actions.
6. Khi có sự cố: **xoay vòng (rotate) toàn bộ secret** mà pipeline có thể truy cập và rà soát log trong khoảng thời gian bị phơi nhiễm.

---

## 3. Policy as Code, quality gate và quản trị cảnh báo

### 3.1. Policy as Code
Nguyên tắc: chính sách được viết thành code, quản lý version trong Git, được review và kiểm thử như mã ứng dụng, rồi thực thi tự động ở hai nơi: (a) trong CI, với Conftest hoặc Checkov chạy trên manifest/Terraform; (b) ở admission controller của Kubernetes, với Kyverno hoặc OPA Gatekeeper. NIST SP 800-204C xếp *policy as code* thành một loại code riêng, có pipeline riêng.

**Conftest (Rego, cú pháp OPA v1 với từ khóa `contains` và `if`)**, trích theo README chính thức ([open-policy-agent/conftest](https://github.com/open-policy-agent/conftest)). Conftest mới nhất là v0.71.1 (10/2026), OPA mới nhất là v1.23.3 (12/2026).

```rego
# policy/deployment.rego
package main

deny contains msg if {
  input.kind == "Deployment"
  not input.spec.template.spec.securityContext.runAsNonRoot
  msg := "Containers must not run as root"
}
```
Chạy trong CI bằng lệnh `conftest test k8s/deployment.yaml`. Khi có rule `deny` bị vi phạm, lệnh trả mã lỗi khác 0 và pipeline fail.

**Kyverno (CEL-based `ValidatingPolicy`, `apiVersion: policies.kyverno.io/v1`).** Đây là kiểu policy mà tài liệu Kyverno hiện tại giới thiệu (bên cạnh MutatingPolicy, GeneratingPolicy, DeletingPolicy, ImageValidatingPolicy) và có hướng dẫn migrate từ API cũ (`kyverno.io/v1` `ClusterPolicy`) ([Kyverno – Policy types](https://kyverno.io/docs/policy-types/)). Kyverno mới nhất là v1.20.0 (11/2026).

```yaml
apiVersion: policies.kyverno.io/v1
kind: ValidatingPolicy
metadata:
  name: disallow-latest-tag
spec:
  validationActions: [Deny]
  matchConstraints:
    resourceRules:
      - apiGroups: ['']
        apiVersions: [v1]
        operations: [CREATE, UPDATE]
        resources: [pods]
  validations:
    - message: "Image phải có tag cố định, không dùng :latest"
      expression: "object.spec.containers.all(c, !c.image.endsWith(':latest'))"
```
Ví dụ được viết theo cấu trúc trong tài liệu ([Kyverno ValidatingPolicy](https://kyverno.io/docs/policy-types/validating-policy/)); biểu thức CEL **chưa được chạy thử**. Để xác minh chữ ký cosign ở admission, dùng `ImageValidatingPolicy`.

### 3.2. Quality gate và branch protection
- **Quality gate** là điều kiện bắt buộc phải đạt thì pipeline mới được đi tiếp. Ví dụ: không có finding SAST mức High/Critical *mới* (so với baseline), không có dependency mới có CVE mức ≥ high, không có secret, image không có CRITICAL đã có bản vá, artifact phải có chữ ký và SBOM.
- **Chỉ chặn với lỗi mới (new code / diff-aware)**. Nợ bảo mật cũ (backlog) xử lý theo SLA riêng. Nếu chặn cả lỗi cũ, đội phát triển sẽ có xu hướng tắt công cụ.
- **GitHub branch protection / rulesets**: yêu cầu PR review (CODEOWNERS cho thư mục nhạy cảm), required status checks (các job ở mục 2.3), signed commits, chặn force-push. **Code scanning merge protection** trong rulesets chặn merge khi tool bắt buộc (ví dụ CodeQL) báo alert từ một ngưỡng trở lên. Ngưỡng được chọn như sau: với *Security alerts* là None, Critical, High or higher, Medium or higher, All; với *Alerts* là None, Errors, Errors and Warnings, All. Rulesets cũng chặn merge khi phân tích chưa chạy xong hoặc khi tool chưa được cấu hình ([GitHub Docs – Merge protection](https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection)).
- Quyền bỏ qua gate (bypass) cần được giới hạn và ghi log. Nếu ngoại lệ phải có người phê duyệt và có ngày hết hạn.

### 3.3. Quản lý false positive và triage
Quy trình đề xuất (tổng hợp từ thực hành, không phải một chuẩn cụ thể):
1. **Dedup và tập trung kết quả**: đưa mọi kết quả về SARIF hoặc vào ASPM/DefectDojo để có một nơi triage duy nhất.
2. **Phân loại** từng finding: *True positive* → tạo ticket theo SLA mức độ; *False positive* → đánh dấu trong tool (ví dụ `nosemgrep`, `.trivyignore`, `rules.tsv` của ZAP, `#checkov:skip=CKV_...`) và **bắt buộc ghi lý do**; *Accepted risk* → có người phê duyệt và có ngày hết hạn.
3. **Ưu tiên theo rủi ro thực tế**, không chỉ dựa vào CVSS. Kết hợp CISA KEV, EPSS, khả năng tiếp cận được (reachability), mức phơi nhiễm ra internet và độ nhạy của dữ liệu.
4. **Tinh chỉnh định kỳ**: rule nào có tỷ lệ false positive cao thì tắt hoặc sửa. Tỷ lệ false positive cũng là một metric cần đo (xem mục 5).
5. **Phản hồi trong PR**: comment kèm hướng dẫn sửa, giúp giảm *alert fatigue*.

### 3.4. Security Champions (OWASP Security Champions Guide)
OWASP Security Champions Guide (leaders: Cheyenne Seur, Michael Bernhardt, Irfaan Santoe) gồm một *Manifesto* với **10 nguyên tắc** và một phần Guide giải thích từng nguyên tắc. Hướng dẫn mang tính gợi ý, tổ chức tự chọn cái phù hợp, không bắt buộc:

1. Be passionate about security
2. Start with a clear vision for your program
3. Secure management support
4. Nominate a dedicated captain
5. Trust your champions
6. Create a community
7. Promote knowledge sharing
8. Reward responsibility
9. Invest in your champions
10. Anticipate personnel changes

Nguồn: [OWASP Developer Guide – Security Champions Guide](https://devguide.owasp.org/en/08-culture-process/02-security-champions/02-security-champions-guide/), [OWASP Security Champions Guide project](https://owasp.org/www-project-security-champions-guide/).

Vai trò thực tế của champion trong DevSecOps: tham gia threat modeling ở sprint planning, là người triage đầu tiên cho finding của nhóm mình, duy trì file ignore/suppression, và phản hồi lại cho đội AppSec về các rule gây nhiễu.

---

## 4. Tích hợp SSDLC vào Scrum/Agile

### 4.1. Microsoft SDL for Agile (SDL-Agile)
SDL-Agile là tài liệu lưu trữ của Microsoft (bản © 2012, thuộc SDL 5.x; bài MSDN Magazine giới thiệu SDL-Agile từ 11/2008). Tài liệu xếp các yêu cầu SDL thành 3 nhóm theo **tần suất thực hiện**:

| Nhóm | Quy tắc (trích ý từ tài liệu) | Ví dụ trong tài liệu |
|---|---|---|
| **Every-sprint** | Phải hoàn thành **trong mọi sprint**, bất kể sprint dài 2 tuần hay 2 tháng. Nếu không, sprint bị coi là chưa xong và **không được phát hành**, kể cả bản alpha/beta | Chạy công cụ phân tích hằng ngày hoặc mỗi build; threat model mọi tính năng mới; mọi thành viên học ít nhất 1 khóa bảo mật trong năm qua; dùng thư viện filter/escape cho mọi output web; chỉ dùng mật mã mạnh (AES, RSA, SHA-256 trở lên) |
| **Bucket** | Có 3 bucket: *verification tasks* (chủ yếu là fuzzing và công cụ phân tích), *design review*, *planning*. Mỗi sprint làm **ít nhất 1 yêu cầu từ mỗi bucket**. **Không yêu cầu nào được bỏ quá 6 tháng** | Verification: fuzzing file/ActiveX, attack surface analysis, binary analysis (BinScope). Design review: privacy review, review thiết kế crypto. Planning: cập nhật security bug bar, cập nhật danh bạ ứng cứu sự cố |
| **One-time** | Làm một lần cho mỗi dự án, có thời gian ân hạn **từ 1 tháng đến 1 năm** tùy độ khó | Chọn security advisor (hạn 1 tháng); nâng cấp lên compiler mới nhất (hạn 1 năm); tạo baseline threat model |

Nguồn: [SDL-Agile Requirements (Microsoft Learn, previous versions)](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ee790620(v=msdn.10)), [Appendix Q – Bucket Requirements](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ee790611(v=msdn.10)), [MSDN Magazine 11/2008](https://learn.microsoft.com/en-us/archive/msdn-magazine/2008/november/agile-sdl-streamline-security-practices-for-agile-development).

> Lưu ý: đây là tài liệu lịch sử. Các ví dụ như ActiveX hay BinScope đã lỗi thời, nhưng **cách chia theo tần suất** vẫn rất hữu ích khi thiết kế DevSecOps ngày nay. Microsoft SDL hiện tại (trang securityengineering/sdl) không còn trình bày SDL-Agile như một biến thể riêng **(nhận định của tác giả, chưa xác minh bằng tuyên bố chính thức)**.

### 4.2. Ánh xạ vào Scrum hiện đại

| Sự kiện / artifact Scrum | Hoạt động bảo mật |
|---|---|
| Product Backlog | **Security user story** (ví dụ: "Là người dùng, tôi muốn được thông báo khi có đăng nhập từ thiết bị mới để phát hiện chiếm đoạt tài khoản"), **abuse/misuse case** ("Là kẻ tấn công, tôi thử credential stuffing vào /login"), yêu cầu phi chức năng lấy từ OWASP ASVS |
| Backlog refinement | Gắn nhãn `security-sensitive` cho các story liên quan đến xác thực, phân quyền, thanh toán, dữ liệu cá nhân, upload file hoặc API công khai |
| Sprint Planning | **Threat modeling nhẹ** (STRIDE hoặc "4 câu hỏi" của Threat Modeling Manifesto) cho các story đã gắn nhãn; ước lượng thêm công việc bảo mật vào story point |
| Daily / Dev | Pre-commit hook (gitleaks), IDE plugin SAST, pair review với champion |
| **Definition of Done** | Đạt các quality gate CI (mục 3.2); không có finding High/Critical mới chưa triage; threat model được cập nhật nếu kiến trúc thay đổi; có test cho các abuse case; dependency mới qua dependency review; log/audit cho hành động nhạy cảm |
| Sprint Review | Demo cả kiểm soát bảo mật (ví dụ MFA, rate limit), không chỉ tính năng |
| Retrospective | Xem lại các vấn đề bảo mật bị lọt (escape), các rule gây nhiễu và metric MTTR |
| Mỗi N sprint (kiểu "bucket") | Pentest có phạm vi giới hạn, fuzzing, review cấu hình cloud, diễn tập IR, cập nhật bug bar |
| Một lần / mỗi quý | Đánh giá SAMM/DSOMM, đào tạo bảo mật, baseline threat model cho hệ thống |

---

## 5. Đo lường: metrics, DORA, SAMM và số liệu ngành

### 5.1. Bộ metrics SSDLC/DevSecOps

| Metric | Công thức gợi ý | Ý nghĩa / lưu ý |
|---|---|---|
| **MTTR theo mức độ** (Mean/Median Time To Remediate) | trung bình (hoặc trung vị) của (ngày đóng − ngày phát hiện), tính riêng từng mức severity | Nên dùng **trung vị và P90** vì phân phối thường lệch. So sánh với SLA (ví dụ Critical 7 ngày, High 30 ngày; đây là ví dụ nội bộ, không phải chuẩn) |
| **Tỷ lệ tuân thủ SLA** | số finding đóng đúng hạn / tổng số finding đến hạn | Dễ báo cáo lên lãnh đạo |
| **Vulnerability density** | số lỗ hổng / KLOC (hoặc / ứng dụng) | Chỉ so sánh được khi cùng tool và cùng bộ rule |
| **Escape rate** (defect escape) | số lỗ hổng phát hiện **sau** release (pentest, bug bounty, sự cố) / tổng số lỗ hổng | Đo hiệu quả shift-left. Escape rate càng giảm càng tốt |
| **Security debt / backlog age** | số finding mở > 1 năm; tuổi trung vị của backlog | Veracode định nghĩa security debt là lỗi tồn tại hơn 1 năm (xem 5.4) |
| **Độ phủ công cụ (coverage)** | số repo/pipeline có SAST, SCA, secret scan, IaC scan / tổng số repo | Đây là leading indicator, có thể đo ngay từ đầu |
| **Tỷ lệ false positive** | số finding bị đánh dấu FP / tổng số finding đã triage | Nếu cao thì cần tinh chỉnh rule |
| **Fix rate / burn-down** | số finding đóng / số finding mở mới trong kỳ | Nếu < 1 thì nợ bảo mật đang tăng |
| **Tỷ lệ build bị chặn bởi gate và tỷ lệ bypass** | số lần bypass / số lần bị chặn | Bypass tăng là dấu hiệu gate quá chặt hoặc văn hóa bảo mật yếu |
| **Supply-chain hygiene** | % action/dependency được pin; % artifact có SBOM và chữ ký; % dependency có CVE đã biết (ưu tiên những CVE thuộc KEV) | Gắn với các bài học ở mục 2.4 |
| **Độ phủ threat model** | số tính năng `security-sensitive` có threat model / tổng số tính năng đó | |
| **Con người** | % developer được đào tạo; số champion / số đội | |
| **Mức trưởng thành** | điểm SAMM/DSOMM qua từng năm | Mục 5.3 và 6 |

### 5.2. DORA metrics và mối liên hệ với bảo mật
**DORA** (DevOps Research and Assessment, hiện thuộc Google Cloud) hiện dùng **mô hình 5 metric**, chia làm 2 nhóm ([dora.dev – DORA metrics](https://dora.dev/guides/dora-metrics/)):
- **Throughput**: *change lead time* (từ lúc commit đến lúc chạy trên production), *deployment frequency*, *failed deployment recovery time*.
- **Instability**: *change fail rate* (tỷ lệ deploy phải rollback hoặc hotfix), *deployment rework rate* (tỷ lệ deploy không theo kế hoạch, phát sinh do sự cố production).

Quá trình phát triển các metric ([A history of DORA's software delivery metrics](https://dora.dev/insights/dora-metrics-history/)): năm 2014 bắt đầu nghiên cứu với 4 biến; năm 2015 hình thành mô hình "four keys"; năm 2021 mở rộng *availability* thành *reliability*; năm 2023 đổi **MTTR thành *failed deployment recovery time*** (chỉ tính sự cố do thay đổi gây ra); năm 2024 thêm *rework rate* và chuyển sang mô hình 5 metric.

**Liên hệ với bảo mật:**
- Báo cáo **2022 Accelerate State of DevOps** lấy chủ đề chính là bảo mật chuỗi cung ứng phần mềm, dùng SLSA và NIST SSDF làm khung đánh giá. Phát hiện quan trọng nhất: **văn hóa tổ chức kiểu "generative"** (Westrum) là yếu tố dự báo mạnh nhất cho mức áp dụng thực hành bảo mật, mạnh hơn cả yếu tố công nghệ. Báo cáo cũng cho thấy dùng CI/CD và source control đi kèm với mức áp dụng SLSA cao hơn ([Google Cloud blog](https://cloud.google.com/blog/products/devops-sre/dora-2022-accelerate-state-of-devops-report-now-out/), [báo cáo PDF](https://dora.dev/research/2022/dora-report/2022-dora-accelerate-state-of-devops-report.pdf)). Các con số cụ thể được báo chí trích (63% áp dụng quét bảo mật trong CI/CD; nhóm có thực hành bảo mật thấp có odds burnout cao gấp 1,4 lần) hiện **chỉ được xác nhận qua nguồn thứ cấp** (InfoQ, DevOps.com) **(chưa đối chiếu PDF gốc)**.
- Báo cáo DORA gần nhất là **2025 *State of AI-assisted Software Development*** (công bố 23/09/2025, khảo sát gần 5.000 người). Tên báo cáo đã bỏ chữ "DevOps". Đến 12/2026 chưa tìm thấy báo cáo DORA 2026 ([Google Cloud blog 23/09/2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report), [DORA 2025 year in review](https://dora.dev/insights/dora-2025-year-in-review/)).
- **Cách dùng DORA trong SSDLC**: *change lead time* và *deployment frequency* quyết định tốc độ đưa **bản vá bảo mật** ra production. Gate làm lead time tăng mạnh cho thấy cần tối ưu (chạy song song, chỉ quét phần diff). *Change fail rate* giúp phát hiện các bản vá vội vàng gây lỗi. Nên đặt MTTR lỗ hổng cạnh lead time: nếu lead time là 1 ngày mà MTTR Critical là 60 ngày thì nút thắt nằm ở khâu triage và ưu tiên, không phải ở pipeline.

### 5.3. OWASP SAMM scoring
SAMM v2 có 5 business function, 15 practice, mỗi practice gồm 2 stream; mỗi stream có 3 maturity level. Mỗi activity được trả lời bằng một trong 4 lựa chọn ([OWASP SAMM – Percent to Target and Progress to Date](https://owaspsamm.org/blog/samm-relative-scoring/)):

| Câu trả lời | Điểm |
|---|---|
| No | 0 |
| Yes, for some | 0.25 |
| Yes, for half | 0.5 |
| Yes, for most | 1.0 |

Theo quy tắc trong hướng dẫn đánh giá SAMM, nếu **quality criteria** không được đáp ứng đầy đủ thì phải trả lời "No".
- **Điểm stream** = tổng điểm 3 activity, tối đa là 3.
- **Điểm practice** = trung bình của 2 stream. Điểm business function và điểm tổng là trung bình của các cấp bên dưới.
- Năm 2025, nhóm SAMM đề xuất thêm 2 chỉ số để tránh "chạy theo điểm":
  - *Percent to Target* = 1 − (Σ gap / Σ target), trong đó gap = max(0, target − current) cho từng activity.
  - *Progress to Date* = (current − baseline) / (target − baseline).

### 5.4. Số liệu ngành (đã kiểm chứng)

**Verizon DBIR 2026** (bản thứ 19, theo executive summary chính thức):
- Phân tích hơn 31.000 sự cố, trong đó hơn 22.000 vụ là data breach đã xác nhận, tại 145 quốc gia.
- **Khai thác lỗ hổng (exploitation of vulnerabilities) đã trở thành vector truy cập ban đầu phổ biến nhất, chiếm 31%.** Credential abuse, vốn dẫn đầu trước đây, giảm còn 13%.
- Chỉ **26%** lỗ hổng thuộc CISA KEV được vá hoàn toàn trong năm 2025, giảm so với 38% của năm trước. **Thời gian trung vị để vá hoàn toàn là 43 ngày**, tăng từ 32 ngày.
- Ransomware có mặt trong 48% số breach (năm trước 44%). Breach có bên thứ ba liên quan tăng 60% và chiếm 48% tổng số.
- Về khoảng thời gian dữ liệu: executive summary ghi "Oct 2024 through Nov 2025", trong khi Help Net Security ghi 11/2024 đến 10/2025.
Nguồn: [2026 DBIR Executive Summary (PDF)](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf), [Help Net Security 20/05/2026](https://helpnetsecurity.com/2026/05/20/verizon-2026-dbir-findings).

**Verizon DBIR 2025** (để so sánh): khai thác lỗ hổng chiếm 20% vector truy cập ban đầu, tăng 34%, đứng thứ hai sau credential abuse (22%). Phishing chiếm 16%. Bộ dữ liệu gồm 12.195 breach trong 22.052 sự cố, từ 01/11/2023 đến 31/10/2024 ([Verizon news release 2025](https://www.verizon.com/about/news/2025-data-breach-investigations-report)).

**Veracode State of Software Security 2026** (công bố 24/02/2026, phân tích 1,6 triệu ứng dụng):
- **82%** tổ chức có security debt, định nghĩa là lỗi chưa được xử lý sau hơn 1 năm kể từ khi phát hiện. Tỷ lệ này là 74% năm 2025 và 71% năm 2024.
- **60%** tổ chức có *critical* security debt, tức lỗi vừa nghiêm trọng vừa dễ khai thác. Tỷ lệ này là 50% năm 2025 và 46% năm 2024.
- 49% ứng dụng mang security debt (năm trước 42%).
- Các mức tăng "11%" và "20%" mà Veracode công bố là **mức tăng tương đối**, không phải điểm phần trăm.
Nguồn: [Veracode blog 2026 SoSS](https://www.veracode.com/blog/2026-state-of-software-security-report-risky-security-debt/), [Business Wire 24/02/2026](https://www.businesswire.com/news/home/20260224526703/en/Veracode-2026-State-of-Software-Security-Report-Reveals-Four-Out-of-Five-Organizations-Are-Drowning-in-Security-Debt).

**Hàm ý cho SSDLC**: lỗ hổng bị khai thác đã trở thành vector số 1, trong khi thời gian vá trung vị lại tăng. Vì vậy MTTR, tuân thủ SLA và việc ưu tiên theo KEV/EPSS là những metric quan trọng nhất, quan trọng hơn cả số lượng finding.

### 5.5. Ví dụ dashboard KPI (minh họa)

| Nhóm | KPI | Mục tiêu (ví dụ nội bộ) | Tần suất |
|---|---|---|---|
| Tốc độ khắc phục | MTTR trung vị Critical / High | ≤ 7 / ≤ 30 ngày | Tuần |
| | % KEV được vá đúng SLA | ≥ 95% | Tuần |
| Shift-left | Escape rate | giảm theo từng quý | Quý |
| | % repo có đủ secret + SAST + SCA | 100% | Tháng |
| Chất lượng tín hiệu | Tỷ lệ false positive | < 20% | Tháng |
| | Tỷ lệ bypass gate | < 2% số build bị chặn | Tháng |
| Nợ bảo mật | Số finding mở > 365 ngày | giảm | Tháng |
| Chuỗi cung ứng | % action pin SHA; % image có chữ ký và SBOM | 100% | Tuần |
| Delivery (DORA) | Change lead time, deployment frequency, change fail rate, failed deployment recovery time, rework rate | theo baseline của đội | Tháng |
| Tổ chức | Điểm SAMM *Percent to Target*; level DSOMM | tăng hằng năm | Năm |

Các ngưỡng trong bảng là **ví dụ để minh họa**, không lấy từ chuẩn nào. Tổ chức cần tự đặt mục tiêu dựa trên baseline của mình.

---

## 6. Mô hình trưởng thành DevSecOps: OWASP DSOMM

**OWASP DevSecOps Maturity Model (DSOMM)** do Timo Pagel khởi xướng từ năm 2017. Bản data mới nhất là **v5.1.0 (21/09/2026)**, gồm **6 dimension** với các sub-dimension sau (đối chiếu trực tiếp với repo dữ liệu chính thức):

| Dimension | Sub-dimension |
|---|---|
| **Build and Deployment** | Build, Deployment, Patch Management |
| **Culture and Organization** | Design, Education and Guidance, Process |
| **Implementation** | Application Hardening, Development and Source Control, Identity and Access Management, Infrastructure Hardening |
| **Information Gathering** | Logging, Monitoring, Test KPI |
| **Test and Verification** | Application Tests, Consolidation, Dynamic Depth for Applications, Dynamic Depth for Infrastructure, Static Depth for Applications, Static Depth for Infrastructure, Test Intensity |
| **Agentic AI** (mới) | Data Protection, Guidance, Isolation, Verification |

**5 maturity level** (trích từ `meta.yaml`):
1. Basic understanding of security practices
2. Adoption of basic security practices
3. High adoption of security practices
4. Very high adoption of security practices
5. Advanced deployment of security practices at scale

Mỗi activity được gắn level, độ khó triển khai (knowledge, time, resources) và mức hữu ích (usefulness). Tiến độ được ghi nhận theo 4 trạng thái: Not implemented (0%), Started (20%), Partly implemented (50%, áp dụng cho ít nhất một nửa số ứng dụng), Fully implemented (100%). Lưu ý: không phải sub-dimension nào cũng có activity ở cả 5 level.

Cách dùng: DSOMM thiên về khía cạnh kỹ thuật của pipeline và hạ tầng, còn SAMM bao quát cả quản trị (governance). Có thể dùng SAMM cho đánh giá cấp tổ chức và DSOMM cho lộ trình kỹ thuật của từng đội. Nếu so sánh qua các năm, hãy cố định phiên bản model.

Nguồn: [DSOMM (app)](https://github.com/devsecopsmaturitymodel/DevSecOps-MaturityModel), [DSOMM data](https://github.com/devsecopsmaturitymodel/DevSecOps-MaturityModel-data), [dsomm.owasp.org](https://dsomm.owasp.org).

---

## 7. "Sửa lỗi sau phát hành tốn gấp 100 lần": con số đáng tin đến đâu?

**Nguồn gốc thường được trích**: một biểu đồ ghi chú *"IBM Systems Sciences Institute"*, trong đó chi phí sửa lỗi ở pha design là 1 và ở pha maintenance là 100. Các tỷ lệ trung gian (ví dụ 6,5 hay 15) mà nhiều bài viết đưa ra **không khớp nhất quán** với biểu đồ gốc theo phân tích của Bossavit. Biểu đồ được phổ biến chủ yếu qua giáo trình *Software Engineering: A Practitioner's Approach* của Roger Pressman. Pressman trích nguồn là "course notes" của một khóa đào tạo IBM năm 1981.

**Kết quả kiểm tra nguồn gốc:**
- Laurent Bossavit (*The Leprechauns of Software Engineering*) truy ngược và thấy "IBM Systems Sciences Institute" là **một chương trình đào tạo nội bộ của IBM, không phải viện nghiên cứu**. Không tìm được dữ liệu gốc. Ông cho rằng người giảng có thể đã lấy tài liệu từ một nguồn khác, chứ nghiên cứu không phải do IBM thực hiện. Nếu có dữ liệu thì cũng không mới hơn năm 1981 ([The Register, 22/07/2021](https://www.theregister.com/2021/07/22/bugs_expense_bs/), [Bossavit – gist "Pressman Ratios"](https://gist.github.com/Morendil/6d664bf990c17ea0f88f9bb0cc403c64)).
- Các tỷ lệ tương tự mà nhiều nơi gán cho Boehm & Basili cũng **không xuất hiện** trong bài báo được trích ([Hillel Wayne](https://buttondown.com/hillelwayne/archive/i-ing-hate-science/)).
- **Bằng chứng thực nghiệm ngược chiều**: Menzies, Nichols, Shull & Layman, *"Are delayed issues harder to resolve? Revisiting cost-to-fix of defects throughout the lifecycle"*, *Empirical Software Engineering* 22(4):1903–1935, 2017. Nghiên cứu dùng dữ liệu 171 dự án (2006–2014) và **không tìm thấy "delayed issue effect"**: công sức sửa lỗi ở pha sau không lớn hơn một cách nhất quán hay đáng kể ([arXiv:1609.04886](https://arxiv.org/abs/1609.04886)).
- Hillel Wayne cho rằng các nghiên cứu khác nhau định nghĩa "defect", "muộn" và "đắt" theo những cách khác nhau. Bằng chứng chỉ *tạm thời* ủng hộ ý tưởng ở dạng yếu.

**Kết luận nên trình bày trong tài liệu học thuật:**
- **Không nên trích "100x (IBM Systems Sciences Institute)" như một sự thật đã được kiểm chứng.** Nếu trích, cần ghi rõ đây là con số có nguồn gốc không truy được và đang bị tranh cãi.
- Lập luận ủng hộ shift-left vẫn đứng vững nếu dựa trên **cơ chế cụ thể** thay vì một hệ số chung: lỗi thiết kế (ví dụ thiếu phân quyền theo đối tượng) đòi hỏi sửa kiến trúc; lỗ hổng đã phát hành phải trải qua quy trình advisory, vá trên nhiều phiên bản và có nguy cơ bị khai thác (DBIR 2026: khai thác lỗ hổng là vector số 1, thời gian vá trung vị 43 ngày); secret bị lộ trong Git phải rotate và viết lại lịch sử commit. Phản hồi sớm trong PR cũng rẻ hơn vì lập trình viên vẫn còn nắm ngữ cảnh của đoạn code.

---

## 8. Tóm tắt các điểm cần chỉnh trong `ssdlc-theory.md` (mục 1.2, 4, 5)

| Vị trí | Hiện trạng | Đề xuất |
|---|---|---|
| 1.2 – "chi phí sửa lỗi tăng mạnh..." | Nói chung chung, ngầm dựa vào "100x" | Thêm câu ghi chú về độ tin cậy, dẫn tới mục 7 của tài liệu này |
| 4 – sơ đồ pipeline | Đặt "IaC scan" và "Policy-as-code (OPA)" ở pha Deploy | IaC scan nên làm sớm từ PR/Build; ở Deploy là admission control (Kyverno/Gatekeeper) |
| 4 – nguyên tắc | Thiếu yêu cầu bảo mật chính pipeline | Bổ sung: pin action bằng SHA, least-privilege `permissions`, OIDC, immutable releases (bài học tj-actions 2025, trivy-action 2026) |
| 4 – Agile | Chưa nhắc SDL-Agile | Bổ sung mô hình every-sprint / bucket / one-time (mục 4.1) |
| 5 – MTTR | "MTTR" chỉ dùng cho remediation, dễ nhầm với MTTR của DORA | Ghi rõ DORA đã đổi MTTR thành *failed deployment recovery time* (2023) và hiện dùng 5 metric (2024) |
| 5 – thiếu | Không có DORA, SAMM scoring, số liệu ngành | Bổ sung theo mục 5.2 đến 5.4 |

---

## Nguồn tham khảo

**Định nghĩa và khung tham chiếu**
- NIST SP 800-204C (03/2022): https://csrc.nist.gov/pubs/sp/800/204/c/final
- NIST news 08/03/2022: https://www.nist.gov/news-events/news/2022/03/nist-publishes-sp-800-204c-implementation-devsecops-microservices-based
- DoD Enterprise DevSecOps Reference Design v1.0: https://dodcio.defense.gov/Portals/0/Documents/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20v1.0_Public%20Release.pdf
- DoD Reference Design – CNCF Kubernetes: https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20-%20CNCF%20Kubernetes%20w-DD1910_cleared_20211022.pdf
- DoD DevSecOps Change Log: https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Change%20Log_DoD-CIO.pdf
- OWASP DevSecOps Guideline: https://owasp.org/www-project-devsecops-guideline/
- SC World (nguồn gốc thuật ngữ): https://www.scworld.com/perspective/devsecops-needs-less-hype-more-adoption-in-2018

**Pipeline và chuỗi cung ứng**
- github/codeql-action: https://github.com/github/codeql-action
- gitleaks/gitleaks-action: https://github.com/gitleaks/gitleaks-action
- aquasecurity/trivy-action: https://github.com/aquasecurity/trivy-action
- bridgecrewio/checkov-action: https://github.com/bridgecrewio/checkov-action
- anchore/sbom-action: https://github.com/anchore/sbom-action
- sigstore/cosign-installer: https://github.com/sigstore/cosign-installer
- zaproxy/action-baseline: https://github.com/zaproxy/action-baseline
- actions/dependency-review-action: https://github.com/actions/dependency-review-action
- CVE-2025-30066 (NVD): https://nvd.nist.gov/vuln/detail/CVE-2025-30066
- CISA alert tj-actions: https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066
- GHSA-69fq-xp46-6x23 / CVE-2026-33634 (Trivy): https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23
- GitHub – SHA pinning policy (15/08/2025): https://github.blog/changelog/2025-08-15-github-actions-policy-now-supports-blocking-and-sha-pinning-actions/
- GitHub – Immutable releases GA (28/10/2025): https://github.blog/changelog/2025-10-28-immutable-releases-are-now-generally-available/
- GitHub Docs – Secure use reference: https://docs.github.com/en/actions/reference/security/secure-use
- GitHub Docs – Code scanning merge protection: https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection

**Policy as Code**
- Conftest: https://github.com/open-policy-agent/conftest
- Kyverno policy types: https://kyverno.io/docs/policy-types/
- Kyverno ValidatingPolicy: https://kyverno.io/docs/policy-types/validating-policy/

**Agile và con người**
- Microsoft SDL-Agile Requirements: https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ee790620(v=msdn.10)
- SDL-Agile Appendix Q: https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ee790611(v=msdn.10)
- MSDN Magazine 11/2008, Agile SDL: https://learn.microsoft.com/en-us/archive/msdn-magazine/2008/november/agile-sdl-streamline-security-practices-for-agile-development
- OWASP Security Champions Guide: https://devguide.owasp.org/en/08-culture-process/02-security-champions/02-security-champions-guide/

**Đo lường và mô hình trưởng thành**
- DORA metrics: https://dora.dev/guides/dora-metrics/
- History of DORA metrics: https://dora.dev/insights/dora-metrics-history/
- DORA 2022 report: https://dora.dev/research/2022/dora-report/2022-dora-accelerate-state-of-devops-report.pdf
- Google Cloud blog DORA 2022: https://cloud.google.com/blog/products/devops-sre/dora-2022-accelerate-state-of-devops-report-now-out/
- DORA 2025 announcement: https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- OWASP SAMM relative scoring: https://owaspsamm.org/blog/samm-relative-scoring/
- OWASP DSOMM: https://github.com/devsecopsmaturitymodel/DevSecOps-MaturityModel-data
- Verizon 2026 DBIR Executive Summary: https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf
- Verizon 2025 DBIR release: https://www.verizon.com/about/news/2025-data-breach-investigations-report
- Veracode 2026 SoSS: https://www.veracode.com/blog/2026-state-of-software-security-report-risky-security-debt/

**Chi phí sửa lỗi**
- The Register (2021): https://www.theregister.com/2021/07/22/bugs_expense_bs/
- Bossavit, Pressman Ratios: https://gist.github.com/Morendil/6d664bf990c17ea0f88f9bb0cc403c64
- Hillel Wayne: https://buttondown.com/hillelwayne/archive/i-ing-hate-science/
- Menzies et al. (2017), EMSE 22(4): https://arxiv.org/abs/1609.04886

---

## Ghi chú kiểm định

- Ngày kiểm định: 23/12/2026 (kiểm định viên độc lập).
- Đã kiểm chứng khoảng 60 khẳng định: 11 SHA của action cùng tag mới nhất, và SHA của scorecard-action v2.6.0, harden-runner v2.24.1 (qua GitHub API). Ngoài ra đã kiểm tên input trong README, cú pháp YAML (parse được), GHSA-69fq-xp46-6x23, NVD CVE-2025-30066, changelog GitHub ngày 15/08/2025 và 28/10/2025, merge protection, NIST SP 800-204C, OWASP DevSecOps Guideline, Security Champions, DSOMM v5.1.0 (dimension, level, trạng thái), Kyverno ValidatingPolicy, phiên bản Conftest/OPA/Kyverno, SDL-Agile, DORA, SAMM scoring, DBIR 2026, Veracode SoSS 2026 và Menzies et al. 2017.
- Đã sửa 5 lỗi hoặc chỗ thiếu chính xác: ngày và phạm vi tag tj-actions; mốc 22/03 của image Trivy v0.69.5/0.69.6; bỏ chữ "lần đầu" trong mục DBIR (executive summary không nói vậy); permission `pull-requests: write` không có tác dụng nếu không bật `comment-summary-in-pr`; năm của DoD RD v1.0 (đã xác minh là 12/08/2019).
- Chưa kiểm được: tên các pha DoD, DBIR 2025, các con số DORA 2022 lấy từ nguồn thứ cấp, nguồn gốc thuật ngữ DevSecOps (Gartner 2012), DoD change log (bị chặn 403).

