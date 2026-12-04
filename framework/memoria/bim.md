# Memória — bim

Lições aprovadas por humano. Formato: `- [AAAA-MM-DD, <projeto>] lição — evidência (norma:ano, item / NC / commit)`.
Não editar direto: propor em `projetos/<id>/retrospectiva.md`.

## Lições
- [2026-12-03, 2026-01-residencia-toledo] Usar famílias reais da biblioteca .bimf do time desde o P2; .rfa não carrega no BIMCraft e serve só como referência de dimensões — evidência: decisoes #94, #146; BEP R03 (9eebe8d)
- [2026-12-03, 2026-01-residencia-toledo] Registrar no BEP os limites do BIMCraft: cotas não devem virar texto (perdem associatividade), fontes e alturas de texto próprias, IFC sem `IsExternal`/`Pset_*Common`, itens como proxy — evidência: decisoes #161, #163; L-A34
- [2026-12-03, 2026-01-residencia-toledo] Rodar detecção de interferências intra-disciplina (calhas, mobiliário, pórtico) já no P3, mesmo com uma só disciplina — evidência: P4 2b29491 (NC-1 a NC-8)
- [2026-12-03, 2026-01-residencia-toledo] Tolerâncias de interferência precisam de fonte normativa ou aprovação explícita do responsável técnico antes de ativar a matriz — evidência: L-10 (decisoes #15, #132)
- [2026-12-03, 2026-01-residencia-toledo] Ambiente IFC em `<venv IfcOpenShell>` (IfcOpenShell 0.9.0.post1, trimesh 5.2.2, manifold3d, rtree), com versões no BEP — evidência: decisoes #137, #156
