# The Computational Reach of Classical Analogues of Hamiltonian Decoded Quantum Interferometry

Nadav Carmel and Netanel H. Lindner — Department of Physics, Technion – Israel Institute of Technology

On the register of its pilot state, a Pauli Hamiltonian $H$ acts as an $m$-term Pauli operator $\hat H$, and the pilot state of Hamiltonian decoded quantum interferometry (HDQI) is $\mathcal P_\ell(\hat H)\lvert\vec 0\rangle$. When this pilot state has a classical description, such as a matrix product state, expectation values, reduced density matrices, short-time thermal correlators and bit-string samples of HDQI's output follow classically under stated conditions on the code distance $d$; the paper compares these conditions with HDQI's and finds a class of Hamiltonians whose pilot state has bond dimension $\ell+1$.

The paper is `paper/main.tex` with its appendices `paper/appendix_FA_short.tex`, `paper/appendix_list_decoder.tex` and `paper/appendix_split.tex` (compiled: `paper/main.pdf`).

## Talk to this paper

This paper is published with an AI agent under the [Agentic Publication Protocol](https://github.com/LionSR/AgenticPublicationProtocol). Clone this repository and open it in an AI coding agent that reads `AGENTS.md` (Claude Code, Codex, or others) to ask questions about the paper and reproduce its figures.

## Figures

Authoritative figure/table map, commands and quick claim checks: `code/figure-reproduction/README.md`. Fig. 1 is reproduced from `data/fig01_frontier.npz`, and Fig. 5 (Appendix A) from the model code in `code/figure-reproduction/family_FA/` and the measured data in `data/family_FA/`; Figs. 2–4 and Table I are schematic or typeset.

## Reproducing results

Setup, runner prefix and LaTeX requirements: `environment/README.md`. In short, from the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r environment/requirements.txt
.venv/bin/python code/figure-reproduction/fig01_frontier.py
.venv/bin/python code/figure-reproduction/fig05_family_FA.py
```

## Data

`data/README.md` describes `data/fig01_frontier.npz` and the measured data of `data/family_FA/`. No external data is used.

## Citation

```bibtex
@misc{carmel2026classical,
  title={The Computational Reach of Classical Analogues of Hamiltonian Decoded Quantum Interferometry},
  author={Carmel, Nadav and Lindner, Netanel H.},
  year={2026},
  howpublished={\url{https://github.com/nadavcarmeltechnion/classical_reach_pilot_HDQI}}
}
```

## License

Paper, data and documentation: CC-BY-4.0. Code: MIT. See `LICENSE`.
