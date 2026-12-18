"""DT-011: toda RN do §5 e todo caso do §7 da spec têm teste com o nome do ID;
todo nome do Aceite de task concluída tem teste, salvo o trocado por uma
substituição de task concluída."""

import ast
import re
import unittest
from pathlib import Path
from typing import Dict, List, Set, Tuple

RAIZ = Path(__file__).resolve().parent.parent
SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
TASKS = RAIZ / "specs" / "001-motor-reembolso" / "tasks.md"
TESTES = RAIZ / "tests"

# IDs da spec ainda sem teste. Só encolhe: cada task tira os IDs que passou a
# testar, no mesmo commit (tasks.md, "Regras deste arquivo").
PENDENTES: List[str] = (
    ["RN-015"] + ["caso {}".format(n) for n in (66, 67, 68, 70, 71, 72, 73,
                                                 74, 75, 76)]
)


def _secao(texto: str, inicio: str, fim: str) -> str:
    return texto.split(inicio, 1)[1].split(fim, 1)[0]


def ids_da_spec() -> List[str]:
    """RN-NNN dos títulos do §5 e números da tabela do §7, na ordem da spec."""
    texto = SPEC.read_text(encoding="utf-8")
    regras = re.findall(
        r"^### (RN-\d{3}) ",
        _secao(texto, "\n## 5. ", "\n## 6. "),
        re.MULTILINE,
    )
    casos = re.findall(
        r"^\| (\d+) \|",
        _secao(texto, "\n## 7. ", "\n## 8. "),
        re.MULTILINE,
    )
    return regras + ["caso " + n for n in casos]


def prefixo_do_teste(id_spec: str) -> str:
    """'RN-008' → 'test_rn008_'; 'caso 9' → 'test_caso09_' (plan §6)."""
    if id_spec.startswith("RN-"):
        return "test_rn" + id_spec[3:] + "_"
    return "test_caso{:02d}_".format(int(id_spec.split()[1]))


def nomes_de_teste() -> Set[str]:
    """Nomes dos métodos test_* de todos os arquivos test_*.py de tests/."""
    nomes = set()
    for arquivo in TESTES.rglob("test_*.py"):
        arvore = ast.parse(arquivo.read_text(encoding="utf-8"))
        for no in ast.walk(arvore):
            if isinstance(no, ast.FunctionDef) and no.name.startswith("test_"):
                nomes.add(no.name)
    return nomes


def _itens_das_tasks_concluidas(item: str) -> Dict[str, str]:
    """Task marcada [x] → texto do seu item `**<item>:**` ("" se não tem)."""
    texto = TASKS.read_text(encoding="utf-8")
    blocos = re.split(r"^(?=- \[[ x]\] \*\*T-\d{3}\*\*)", texto,
                      flags=re.MULTILINE)
    itens = {}
    for bloco in blocos:
        task = re.match(r"- \[x\] \*\*(T-\d{3})\*\*", bloco)
        if not task:
            continue
        trecho = re.search(
            r"^  - \*\*" + item + r":\*\*(.*?)(?=^  - \*\*|^---|\Z)",
            bloco, re.MULTILINE | re.DOTALL)
        itens[task.group(1)] = trecho.group(1) if trecho else ""
    return itens


def aceite_das_tasks_concluidas() -> Dict[str, List[str]]:
    """Task marcada [x] → nomes test_* entre crases do item Aceite."""
    return {
        task: re.findall(r"`(test_[a-z0-9_]+)`", trecho)
        for task, trecho in _itens_das_tasks_concluidas("Aceite").items()
    }


def substituicoes_das_tasks_concluidas() -> List[Tuple[str, str, str]]:
    """(task, teste antigo, teste novo) do item Substitui das tasks [x]."""
    return [
        (task, antigo, novo)
        for task, trecho in _itens_das_tasks_concluidas("Substitui").items()
        for antigo, novo in re.findall(
            r"`(test_[a-z0-9_]+)`\s*→\s*`(test_[a-z0-9_]+)`", trecho)
    ]


def tem_teste(id_spec: str, nomes: Set[str]) -> bool:
    prefixo = prefixo_do_teste(id_spec)
    return any(nome.startswith(prefixo) for nome in nomes)


class TestRastreabilidade(unittest.TestCase):
    def setUp(self) -> None:
        self.ids = ids_da_spec()
        self.nomes = nomes_de_teste()

    def test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente(self) -> None:
        sem_teste = [
            i for i in self.ids
            if not tem_teste(i, self.nomes) and i not in PENDENTES
        ]
        self.assertEqual(sem_teste, [], "sem teste e fora de PENDENTES")

    def test_dt011_pendente_com_teste_sai_da_lista(self) -> None:
        ja_testados = [i for i in PENDENTES if tem_teste(i, self.nomes)]
        self.assertEqual(ja_testados, [], "já têm teste: tirar de PENDENTES")

    def test_dt011_pendentes_existem_na_spec(self) -> None:
        inexistentes = [i for i in PENDENTES if i not in self.ids]
        self.assertEqual(inexistentes, [], "PENDENTES cita ID fora da spec")

    def test_dt011_task_concluida_tem_teste_de_todo_aceite(self) -> None:
        aceites = aceite_das_tasks_concluidas()
        self.assertNotEqual(aceites, {}, "nenhuma task [x] lida do tasks.md")
        sem_nome = [task for task, nomes in aceites.items() if not nomes]
        self.assertEqual(sem_nome, [], "task [x] sem nome de teste no Aceite")
        substituidos = {
            antigo for _, antigo, novo in substituicoes_das_tasks_concluidas()
            if novo in self.nomes
        }
        faltando = [
            task + ": " + nome
            for task, nomes in aceites.items()
            for nome in nomes
            if nome not in self.nomes and nome not in substituidos
        ]
        self.assertEqual(faltando, [], "Aceite de task [x] sem teste")

    def test_dt011_substituicao_aponta_teste_existente(self) -> None:
        problemas = []
        for task, antigo, novo in substituicoes_das_tasks_concluidas():
            if novo not in self.nomes:
                problemas.append(task + ": " + novo + " não existe")
            if antigo in self.nomes:
                problemas.append(task + ": " + antigo + " ainda existe")
        self.assertEqual(problemas, [], "substituição de task [x] inválida")


if __name__ == "__main__":
    unittest.main()
