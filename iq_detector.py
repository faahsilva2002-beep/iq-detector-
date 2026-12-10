
from collections import Counter

class BacBoDetector:

    def __init__(self):
        self.history = []
        self.pattern_counts = Counter()

    def add_result(self, result):
        result = str(result).strip().upper()

        aliases = {
            "EMPATE": "T",
            "TIE": "T",
            "VERMELHO": "R",
            "RED": "R",
            "AZUL": "B",
            "BLUE": "B"
        }

        result = aliases.get(result, result)

        if result not in ["T", "R", "B"]:
            return False

        self.history.append(result)

        if len(self.history) >= 3:
            pattern = tuple(self.history[-3:])

            if pattern in [
                ("T", "R", "B"),
                ("T", "B", "R")
            ]:
                self.pattern_counts[pattern] += 1

        return True

    def snapshot(self):
        total = sum(self.pattern_counts.values())

        alerta = "Nenhum padrão identificado"

        if total >= 3:
            alerta = "ALERTA: padrão identificado pela terceira vez!"

        return {
            "status": "Monitoramento ativo",
            "total": len(self.history),
            "ultimos_60": self.history[-60:],
            "padrao_empate_vermelho_azul":
                self.pattern_counts[("T", "R", "B")],
            "padrao_empate_azul_vermelho":
                self.pattern_counts[("T", "B", "R")],
            "ocorrencias": total,
            "alerta": alerta
        }
