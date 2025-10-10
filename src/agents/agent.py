"""
Root agent template based on Google's ADK Agent.

This module provides a minimal, typed factory for constructing the root
agent using Google's Agent Development Kit (ADK). Extend the configuration
or pass tools to customize behavior for the AI Travel Agent app.
"""

from __future__ import annotations

from google.adk.agents import Agent
from dataclasses import dataclass
from typing import Any, Optional, Sequence
import logging


logger = logging.getLogger(__name__)


@dataclass(slots=True)
class RootAgentConfig:
    """Configuration values for the root ADK agent."""

    name: str = "root_agent"
    description: str = (
        """
        Top-level coordinator for AI Travel Agent. 
        Handles user goals and delegates to tools or sub-agents as needed.
        """
    )
    model_name: str = "gemini-2.0-flash"
    temperature: float = 0.7
    system_instruction: str = (
        """
        You are the root coordinator for a travel planning agent.
        Gather requirements, use tools when helpful, and return concise, actionable answers.
        """
    )


def create_root_agent(
    *,
    config: Optional[RootAgentConfig] = None,
    tools: Optional[Sequence[Any]] = None,
) -> Any:
    """Create and return the project's root ADK Agent instance.

    Args:
        config: Optional configuration overrides for the agent.
        tools: Optional sequence of ADK-compatible tool callables.

    Returns:
        An instance of `google.adk.agents.Agent` configured as the root agent.
    """

    cfg = config or RootAgentConfig()

    agent = Agent(
        name=cfg.name,
        model=cfg.model_name,
        description=cfg.description,
        instruction=cfg.system_instruction,
        temperature=cfg.temperature,
        tools=list(tools or []),
    )
    logger.debug("Constructed ADK Agent '%s' with model '%s'", cfg.name, cfg.model_name)
    return agent


def get_default_root_agent() -> Any:
    """Convenience accessor that constructs the default root agent."""
    return create_root_agent()


__all__ = ["RootAgentConfig", "create_root_agent", "get_default_root_agent"]

