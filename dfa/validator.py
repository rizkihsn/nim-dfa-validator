from dfa.state_machine import StateMachine
from dfa.analyzer import NIMAnalyzer


class NIMValidator:

    def __init__(self):
        self.machine = StateMachine()

    def validate(self, nim):
        # Jalankan validasi DFA
        is_valid = self.machine.validate(nim)

        # Hasil dasar
        result = {
            "valid": is_valid,
            "path": self.machine.get_path(),
            "error": self.machine.get_error(),
            "analysis": None
        }

        # Jika valid, lakukan analisis struktur NIM
        if is_valid:
            analyzer = NIMAnalyzer(nim)
            result["analysis"] = analyzer.analyze()

        return result