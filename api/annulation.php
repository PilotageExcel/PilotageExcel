<?php require __DIR__ . '/_outils.php';
$x = recu(); $r = base('rdv_annule_courriel', ['j' => numero($x['jeton'] ?? '')]); if (empty($r['debut'])) fin(['ok' => false]);
fin(['ok' => courriel(CABINET, 'Rendez-vous annulé : ' . ligne($r['entreprise']), '<p><b>' . h($r['entreprise']) . '</b> (' . h($r['nom']) . ') a annulé son rendez-vous du ' . h(quand($r['debut'])) . '.</p><p>Le créneau est de nouveau libre. Retirez-le de votre agenda.</p>')]);
