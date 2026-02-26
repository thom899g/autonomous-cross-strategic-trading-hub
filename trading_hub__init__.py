"""
Autonomous Cross-Strategic Trading Hub
A decentralized network of self-evolving trading systems for dynamic strategy integration.
"""

__version__ = "1.0.0"
__author__ = "Evolution Ecosystem"

from .master_agent import MasterAgent
from .strategies.base_strategy import BaseStrategy
from .strategies.moving_average_strategy import MovingAverageStrategy
from .strategies.mean_reversion_strategy import MeanReversionStrategy
from .firebase_manager import FirebaseManager
from .performance_evaluator import PerformanceEvaluator