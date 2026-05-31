"""Small inline Go2-like URDF fixture for pure unit tests."""

from __future__ import annotations


def minimal_go2_urdf() -> str:
    leg_specs = {
        "FR": ("0.1934 -0.0465 0", "0 -0.0955 0", "-1.5708", "3.4907"),
        "FL": ("0.1934 0.0465 0", "0 0.0955 0", "-1.5708", "3.4907"),
        "RR": ("-0.1934 -0.0465 0", "0 -0.0955 0", "-0.5236", "4.5379"),
        "RL": ("-0.1934 0.0465 0", "0 0.0955 0", "-0.5236", "4.5379"),
    }
    lines = ['<robot name="mini_go2">', '<link name="base"/>']
    for leg, (hip_xyz, thigh_xyz, thigh_lower, thigh_upper) in leg_specs.items():
        lines.extend(
            [
                f'<link name="{leg}_hip"/>',
                f'<link name="{leg}_thigh"/>',
                f'<link name="{leg}_calf"/>',
                f'<link name="{leg}_foot"/>',
                f'<joint name="{leg}_hip_joint" type="revolute">',
                '<parent link="base"/>',
                f'<child link="{leg}_hip"/>',
                f'<origin xyz="{hip_xyz}" rpy="0 0 0"/>',
                '<axis xyz="1 0 0"/>',
                '<limit lower="-1.0472" upper="1.0472" effort="23.7" velocity="30.1"/>',
                '</joint>',
                f'<joint name="{leg}_thigh_joint" type="revolute">',
                f'<parent link="{leg}_hip"/>',
                f'<child link="{leg}_thigh"/>',
                f'<origin xyz="{thigh_xyz}" rpy="0 0 0"/>',
                '<axis xyz="0 1 0"/>',
                f'<limit lower="{thigh_lower}" upper="{thigh_upper}" effort="23.7" velocity="30.1"/>',
                '</joint>',
                f'<joint name="{leg}_calf_joint" type="revolute">',
                f'<parent link="{leg}_thigh"/>',
                f'<child link="{leg}_calf"/>',
                '<origin xyz="0 0 -0.213" rpy="0 0 0"/>',
                '<axis xyz="0 1 0"/>',
                '<limit lower="-2.7227" upper="-0.83776" effort="45.43" velocity="15.70"/>',
                '</joint>',
                f'<joint name="{leg}_foot_joint" type="fixed">',
                f'<parent link="{leg}_calf"/>',
                f'<child link="{leg}_foot"/>',
                '<origin xyz="0 0 -0.213" rpy="0 0 0"/>',
                '</joint>',
            ]
        )
    lines.append("</robot>")
    return "\n".join(lines)
