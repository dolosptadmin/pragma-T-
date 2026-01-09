"""
Tests unitaires pour core/protocols.py

Tests des protocoles OCP, CIG et Scanner.
"""

import pytest
from core.protocols import (
    OCPProtocol,
    OCPPhase,
    CIGCalculator,
    CIGScore,
    CognitiveScanner,
    ScannerMode,
)


class TestCIGScore:
    """Tests pour CIGScore."""

    def test_valid_creation(self) -> None:
        """Test création valide."""
        score = CIGScore(
            logique=0.85,
            empirique=0.80,
            ethique=0.90,
            pragmatique=0.85,
        )
        assert score.logique == 0.85
        assert score.ethique == 0.90
        assert 0 < score.overall < 1

    def test_overall_calculation(self) -> None:
        """Test calcul score global."""
        score = CIGScore(
            logique=1.0,
            empirique=1.0,
            ethique=1.0,
            pragmatique=1.0,
        )
        assert score.overall == 1.0

    def test_is_excellent(self) -> None:
        """Test seuil excellence."""
        excellent = CIGScore(
            logique=0.96,
            empirique=0.95,
            ethique=0.97,
            pragmatique=0.95,
        )
        assert excellent.is_excellent()

        not_excellent = CIGScore(
            logique=0.80,
            empirique=0.80,
            ethique=0.80,
            pragmatique=0.80,
        )
        assert not not_excellent.is_excellent()

    def test_is_acceptable(self) -> None:
        """Test seuil acceptable."""
        acceptable = CIGScore(
            logique=0.85,
            empirique=0.85,
            ethique=0.88,
            pragmatique=0.85,
        )
        assert acceptable.is_acceptable()

    def test_get_weakest_dimension(self) -> None:
        """Test identification dimension faible."""
        score = CIGScore(
            logique=0.90,
            empirique=0.60,  # Plus faible
            ethique=0.85,
            pragmatique=0.80,
        )
        weakest_name, weakest_value = score.get_weakest_dimension()
        assert weakest_name == "empirique"
        assert weakest_value == 0.60

    def test_invalid_score(self) -> None:
        """Test score invalide."""
        with pytest.raises(ValueError):
            CIGScore(
                logique=1.5,  # Invalid
                empirique=0.8,
                ethique=0.9,
                pragmatique=0.8,
            )


class TestOCPProtocol:
    """Tests pour protocole OCP."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        ocp = OCPProtocol()
        assert ocp.get_current_phase() == OCPPhase.OBSERVER

    def test_observe_phase(self) -> None:
        """Test phase Observer."""
        ocp = OCPProtocol()

        ocp.observe({
            "context": {"domain": "test"},
            "inputs": ["input1", "input2"],
            "constraints": ["constraint1"],
            "objectives": ["objective1"],
        })

        assert ocp.get_current_phase() == OCPPhase.OBSERVER
        assert len(ocp.state.observations) == 1

    def test_calibrate_phase(self) -> None:
        """Test phase Calibrer."""
        ocp = OCPProtocol()

        ocp.observe({"context": "test"})
        ocp.calibrate({
            "thresholds": {"quality": 0.9},
            "priorities": ["quality"],
        })

        assert ocp.get_current_phase() == OCPPhase.CALIBRER
        assert len(ocp.state.calibrations) == 1

    def test_produce_phase(self) -> None:
        """Test phase Produire."""
        ocp = OCPProtocol()

        ocp.observe({"context": "test", "inputs": ["a", "b"]})
        ocp.calibrate({"thresholds": {"quality": 0.85}})
        result = ocp.produce()

        assert ocp.get_current_phase() == OCPPhase.PRODUIRE
        assert "production" in result
        assert "cig_score" in result

    def test_phase_order_enforcement(self) -> None:
        """Test respect ordre des phases."""
        ocp = OCPProtocol()

        # Ne peut pas calibrer sans observer
        with pytest.raises(ValueError):
            ocp.calibrate({"thresholds": {}})

    def test_produce_without_calibrate(self) -> None:
        """Test production sans calibration."""
        ocp = OCPProtocol()
        ocp.observe({"context": "test"})

        with pytest.raises(ValueError):
            ocp.produce()

    def test_reset(self) -> None:
        """Test reset du protocole."""
        ocp = OCPProtocol()
        ocp.observe({"context": "test"})
        ocp.calibrate({"thresholds": {}})

        ocp.reset()

        assert ocp.get_current_phase() == OCPPhase.OBSERVER
        assert len(ocp.state.observations) == 0

    def test_multiple_observations(self) -> None:
        """Test observations multiples."""
        ocp = OCPProtocol()

        ocp.observe({"context": "obs1"})
        ocp.observe({"context": "obs2"})
        ocp.observe({"context": "obs3"})

        assert len(ocp.state.observations) == 3


class TestCIGCalculator:
    """Tests pour calculateur CIG."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        calc = CIGCalculator()
        assert calc.axiomes is not None

    def test_calculate_basic(self) -> None:
        """Test calcul basique."""
        calc = CIGCalculator()

        data = {
            "content": "Contenu de test",
            "reasoning": "Car c'est logique",
            "evidence": ["evidence1"],
            "effects": ["effect1"],
        }

        score = calc.calculate(data)

        assert isinstance(score, CIGScore)
        assert 0 <= score.overall <= 1

    def test_calculate_rich_data(self) -> None:
        """Test calcul données riches."""
        calc = CIGCalculator()

        data = {
            "content": "Implémentation avec validation rigoureuse",
            "reasoning": "Car la qualité nécessite donc rigueur",
            "evidence": ["test1", "test2", "review"],
            "effects": ["qualité", "fiabilité"],
            "constraints": ["time", "resources"],
        }

        score = calc.calculate(data)

        # Données riches devraient donner meilleur score
        assert score.overall >= 0.7

    def test_get_improvement_recommendations(self) -> None:
        """Test recommandations amélioration."""
        calc = CIGCalculator()

        low_score = CIGScore(
            logique=0.6,
            empirique=0.5,
            ethique=0.7,
            pragmatique=0.6,
        )

        recommendations = calc.get_improvement_recommendations(low_score)

        assert len(recommendations) > 0
        assert any("empirique" in r.lower() or "evidence" in r.lower()
                   for r in recommendations)


class TestCognitiveScanner:
    """Tests pour Scanner Cognitif."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        scanner = CognitiveScanner()
        assert scanner.axiomes is not None

    def test_quick_scan(self) -> None:
        """Test scan rapide."""
        scanner = CognitiveScanner()

        data = {
            "content": "Contenu à scanner",
            "reasoning": "Avec raisonnement",
        }

        result = scanner.quick_scan(data)

        assert "summary" in result
        assert "health_score" in result
        assert 0 <= result["health_score"] <= 1

    def test_deep_scan(self) -> None:
        """Test scan profond."""
        scanner = CognitiveScanner()

        data = {
            "content": "Analyse mais cependant nuancée",
            "reasoning": "Donc conclusion",
            "evidence": ["data"],
        }

        result = scanner.deep_scan(data)

        assert result.mode == ScannerMode.PROFOND
        assert len(result.findings) > 0
        assert result.confidence > 0.8

    def test_critical_scan(self) -> None:
        """Test scan critique."""
        scanner = CognitiveScanner()

        data = {
            "content": "Contenu avec toujours et jamais contradictoires",
            "confidence": 0.9,
            "uncertainty": 0.1,  # Contradiction potentielle
        }

        result = scanner.critical_scan(data)

        assert result.mode == ScannerMode.CRITIQUE
        assert result.confidence >= 0.9

    def test_scan_empty_data(self) -> None:
        """Test scan données vides."""
        scanner = CognitiveScanner()

        result = scanner.scan({})

        assert "Données vides" in result.anomalies

    def test_pattern_detection(self) -> None:
        """Test détection patterns."""
        scanner = CognitiveScanner()

        data = {
            "field1": "valeur",
            "field2": "autre valeur",
            "nested": {"inner": "value"},
        }

        result = scanner.deep_scan(data)

        assert any("structure" in p for p in result.patterns)

    def test_recommendations_generation(self) -> None:
        """Test génération recommandations."""
        scanner = CognitiveScanner()

        data = {
            "content": "Contenu minimal",
        }

        result = scanner.scan(data, ScannerMode.PROFOND)

        assert len(result.recommendations) > 0


class TestProtocolsIntegration:
    """Tests d'intégration des protocoles."""

    def test_ocp_with_cig(self) -> None:
        """Test OCP avec calcul CIG."""
        ocp = OCPProtocol()

        ocp.observe({
            "context": {"project": "PT Framework"},
            "inputs": ["requirement1", "requirement2"],
            "objectives": ["quality", "maintainability"],
        })

        ocp.calibrate({
            "thresholds": {"cig_minimum": 0.85},
            "priorities": ["ethique", "pragmatique"],
        })

        result = ocp.produce("analysis")

        # Le résultat devrait inclure un CIG score
        assert isinstance(result["cig_score"], CIGScore)

    def test_scanner_validates_production(self) -> None:
        """Test scanner valide production."""
        ocp = OCPProtocol()
        scanner = CognitiveScanner()

        ocp.observe({"context": "validation"})
        ocp.calibrate({"thresholds": {}})
        production = ocp.produce()

        # Scanner la production
        scan_result = scanner.quick_scan(production)

        assert scan_result["health_score"] > 0

    def test_full_protocol_chain(self) -> None:
        """Test chaîne complète de protocoles."""
        # 1. OCP pour production structurée
        ocp = OCPProtocol()
        ocp.observe({
            "context": {"domain": "software"},
            "inputs": ["spec1", "spec2", "spec3"],
            "constraints": ["deadline", "budget"],
            "objectives": ["quality", "performance"],
        })
        ocp.calibrate({
            "thresholds": {"quality": 0.9, "coverage": 0.8},
        })
        production = ocp.produce()

        # 2. CIG pour évaluation
        cig_calc = CIGCalculator()
        cig_score = cig_calc.calculate({
            "content": str(production["production"]),
            "reasoning": "Production OCP structurée",
        })

        # 3. Scanner pour validation finale
        scanner = CognitiveScanner()
        scan = scanner.scan(production, ScannerMode.PROFOND)

        # Assertions
        assert production["cig_score"].overall > 0
        assert cig_score.overall > 0
        assert scan.confidence > 0.7


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
