# Simulation

## Modèle dynamique

Modèle 6DOF réduit, linéarisé autour d'un point de croisière. Les axes
longitudinal et latéral sont découplés. Suffisant pour valider PID et
autopilot, pas pour de la qualification.

## Variables d'état

| Symbole | Unité  | Description               |
|---------|--------|---------------------------|
| pitch   | rad    | Assiette longitudinale    |
| roll    | rad    | Assiette latérale         |
| yaw     | rad    | Cap                       |
| p_rate  | rad/s  | Vitesse angulaire pitch   |
| r_rate  | rad/s  | Vitesse angulaire roll    |
| y_rate  | rad/s  | Vitesse angulaire yaw     |
| V       | m/s    | Vitesse air               |
| h       | m      | Altitude                  |
| vs      | m/s    | Vitesse verticale         |
| x, y    | m      | Position horizontale      |

## Forces aérodynamiques

```
q   = ½ ρ V²
CL  = CL₀ + CLα · pitch
CD  = CD₀ + k · CL²
L   = q · S · CL
D   = q · S · CD
```

Couples de commande :

```
ṗ_rate = K_p · elevator − damp_p · p_rate
ṙ_rate = K_r · aileron  − damp_r · r_rate
ẏ_rate = K_y · rudder   − damp_y · y_rate + 0.6 · roll  (yaw induit)
```

## Intégration

Runge-Kutta d'ordre 4, pas fixe `dt = 0.02 s` (50 Hz). Saturation
physique : pitch ∈ [−60°, 60°], roll ∈ [−80°, 80°], V ≥ 5 m/s, h ≥ 0.

## Perturbations

Modèle de vent type Dryden simplifié : bruit blanc filtré par un premier
ordre de constante de temps τ = 0.5 s, σ proportionnel à l'intensité
configurée (0..1). Le résultat est ajouté aux accélérations angulaires.

## Limites du modèle

- pas de couplages aérodynamiques croisés réels (yaw/roll, etc.) ;
- pas de modèle moteur dynamique (poussée immédiate) ;
- pas d'effet de sol ni de décrochage modélisé ;
- atmosphère ISA fixée à 1000 m.

Le modèle est volontairement pédagogique. Pour tout besoin réaliste,
remplacer `AircraftDynamics` par un modèle JSBSim ou équivalent.
