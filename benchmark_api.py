"""Canonical route & quadrature API module for Sphinx autodoc + napoleon + viewcode."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class RouteContext:
    """跨框架基准子站路由解析上下文结构体。

    Attributes:
        base_path: 子站挂载根路径（例如 ``"/sphinx/"``）。
        slug: 文档相对路径标识（例如 ``"05-code-blocks"``）。
        clean_urls: 是否输出无 ``.html`` 后缀的目录式纯净 URL。
    """

    base_path: str
    slug: str = "index"
    clean_urls: bool = True


def resolve_route(ctx: RouteContext) -> str:
    """将文档章节 ``slug`` 归一化为线上可访问的同源路由地址。

    Args:
        ctx: 包含 ``base_path``、``slug`` 与 ``clean_urls`` 的不可变上下文实例。

    Returns:
        以 ``/`` 开头的标准化同源相对路径字符串。
    """
    prefix = ctx.base_path if ctx.base_path.endswith("/") else f"{ctx.base_path}/"
    normalized = ctx.slug.strip("/")
    if not normalized or normalized == "index":
        return prefix
    return f"{prefix}{normalized}/" if ctx.clean_urls else f"{prefix}{normalized}.html"


def gaussian_midpoint_error(steps: int = 32, bound: float = 4.0) -> float:
    """计算中点黎曼和逼近高斯积分 ``sqrt(pi)`` 的绝对截断误差。

    Args:
        steps: 均匀网格切分步数 ``N``（默认 ``32``）。
        bound: 对称截断积分上下界 ``[-bound, +bound]``。

    Returns:
        数值积分结果与精确值 ``math.sqrt(math.pi)`` 之间的绝对误差。
    """
    dx = (2.0 * bound) / steps
    approx = sum(math.exp(-((-bound + (i + 0.5) * dx) ** 2)) * dx for i in range(steps))
    return abs(approx - math.sqrt(math.pi))
