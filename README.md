# Black & Cyan Manim

검은 배경과 시안색 강조를 사용하는 수학·공학 애니메이션용 Codex 스킬입니다. 한 장면의 물체가 다음 장면에서 어떻게 바뀌는지 보여주고, 동작만으로 설명하기 어려운 부분에 짧은 수식을 붙입니다.

[스킬 본문](skills/manim-black-cyan-ppt/SKILL.md) · [Manim 예제](skills/manim-black-cyan-ppt/examples/) · [연출 가이드](skills/manim-black-cyan-ppt/references/)

![벡터를 성분별로 나누고 변환한 뒤 다시 합치는 과정](skills/manim-black-cyan-ppt/references/vector-matrix.png)

## 설치

[ManimCE](https://www.manim.community/)와 [기본 Manim 스킬](https://github.com/awesome-skills/manim-skill)을 함께 사용합니다. 예제는 macOS에서 Python 3.13과 ManimCE 0.22.1로 확인했습니다. 수식 예제는 Typst 지원이 필요하며 한글 예제는 Apple SD Gothic Neo를 사용합니다.

이 저장소에 접근 가능한 GitHub 계정으로 로그인한 환경에서 Codex에 아래와 같이 요청합니다. 이미 설치한 스킬은 건너뜁니다.

```text
$skill-installer install https://github.com/awesome-skills/manim-skill
```

```text
$skill-installer install https://github.com/peter010905/manim-black-cyan-ppt/tree/main/skills/manim-black-cyan-ppt
```

터미널에서 디자인 스킬만 설치하려면 다음 명령을 사용합니다.

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo peter010905/manim-black-cyan-ppt \
  --path skills/manim-black-cyan-ppt --method git
```

## 사용 예시

```text
$manim-black-cyan-ppt 벡터를 세 고유벡터 방향의 성분으로 분해해 줘.
각 성분을 고유값만큼 늘이거나 줄인 다음, 머리와 꼬리를 이어 합벡터를 보여줘.
```

1. 장면별 동작과 예상 시간을 정하고 정지 시안을 먼저 확인합니다.
2. 장면 번호로 수정 사항을 전달합니다. 시안이 확정되면 “이대로 영상 만들어”라고 요청합니다.
3. 저화질 영상의 실제 프레임을 확인하고 필요하면 최대 다섯 차례 수정·검수합니다. 기본 출력은 1920×1080, 30 fps입니다.

## 예제와 참고 자료

| 주제 | 연출 가이드 | 예제 |
| --- | --- | --- |
| 벡터·행렬 | [성분의 분해와 재합성](skills/manim-black-cyan-ppt/references/vector-matrix.md) | [고유벡터 시안과 애니메이션](skills/manim-black-cyan-ppt/examples/eigenvectors/) |
| 3D 연속 장면 | [시점이 달라져도 같은 물체 추적하기](skills/manim-black-cyan-ppt/references/3d-continuity.md) | [오일러 공식에서 푸리에 변환까지](skills/manim-black-cyan-ppt/examples/euler_to_fourier_3d.py) |
| 공간과 격자 | [3D 환경을 격자로 바꾸고 복원하기](skills/manim-black-cyan-ppt/references/grid-round-trip.md) | [격자 전환 시안](skills/manim-black-cyan-ppt/examples/grid_round_trip.py) |
| GPU 내부 | [카메라 진입](skills/manim-black-cyan-ppt/references/zoom-entry.md) · [연산 흐름](skills/manim-black-cyan-ppt/references/technical-scenes.md) | [GPU 커널](skills/manim-black-cyan-ppt/examples/gpu_kernel_flow.py) |
| 짧은 도식 | [배치와 색상](skills/manim-black-cyan-ppt/references/design.md) | [시안 검수 흐름](skills/manim-black-cyan-ppt/examples/compact_process.py) |

참고 이미지의 출처와 사용 조건은 각 가이드에 기록되어 있습니다. 이 저장소에는 디자인 스킬과 그 안에 포함된 예제 및 참고 자료만 담았습니다.
