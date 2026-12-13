#!/usr/bin/env bash
# Baut die Testumgebung für den Rechtetest: eine Samba-Domäne FIRMA.TEST (Active-Directory-
# kompatibel) mit zwei Freigaben, Benutzern, verschachtelten Gruppen und Windows-ACLs.
#
# Nur für einen Wegwerf-Container gedacht (läuft als root, überschreibt /etc/samba/smb.conf
# und /var/lib/samba). Braucht die Pakete:
#   samba samba-ad-dc winbind smbclient ldap-utils attr
# Alles lauscht nur auf 127.0.0.1.
set -euo pipefail

KENNWORT_ADMIN='Geheim!Pass123'
KENNWORT='Test!Pass123'
WURZEL=/srv/rechtetest
# samba-tool braucht das Python des Systems (dort liegen die Samba-Module).
ST="/usr/bin/python3.12 /usr/bin/samba-tool"
command -v /usr/bin/python3.12 >/dev/null || ST="samba-tool"

pkill -x samba 2>/dev/null || true; sleep 1
rm -rf /var/lib/samba/private/* /var/lib/samba/sysvol /var/lib/samba/*.tdb /var/lib/samba/*.ldb \
       /var/cache/samba/* /etc/samba/smb.conf "$WURZEL"
mkdir -p "$WURZEL/daten" "$WURZEL/leitung" "$WURZEL/masse"

$ST domain provision --realm=FIRMA.TEST --domain=FIRMA --server-role=dc \
    --dns-backend=SAMBA_INTERNAL --adminpass="$KENNWORT_ADMIN" \
    --host-name=dc1 --host-ip=127.0.0.1 >/tmp/rechtetest_provision.log 2>&1

cat > /etc/samba/smb.conf <<EOF
[global]
	netbios name = DC1
	realm = FIRMA.TEST
	server role = active directory domain controller
	workgroup = FIRMA
	server services = -dns
	interfaces = lo
	bind interfaces only = yes
	log level = 1

[sysvol]
	path = /var/lib/samba/sysvol
	read only = No

[netlogon]
	path = /var/lib/samba/sysvol/firma.test/scripts
	read only = No

# Rechte kommen allein aus den Windows-ACLs, nicht aus den Unix-Rechten darunter.
[daten]
	path = $WURZEL/daten
	read only = No
	acl_xattr:ignore system acls = yes

[leitung]
	path = $WURZEL/leitung
	read only = No
	acl_xattr:ignore system acls = yes

# Viele Dateien, nur um zu messen, wie schnell sich Rechte lesen lassen.
[masse]
	path = $WURZEL/masse
	read only = No
	acl_xattr:ignore system acls = yes
EOF
grep -q 'dc1.firma.test' /etc/hosts || echo '127.0.0.1 dc1.firma.test dc1' >> /etc/hosts

samba -D
for i in $(seq 1 40); do
    smbclient -L //127.0.0.1 -U "Administrator%$KENNWORT_ADMIN" >/dev/null 2>&1 && break
    sleep 0.5
done

# --- Benutzer und Gruppen ------------------------------------------------------
for name in anna bernd clara dora emil dienst; do
    $ST user create "$name" "$KENNWORT" >/dev/null
done
for gruppe in Buchhaltung Praktikanten Personal Leitung; do
    $ST group add "$gruppe" >/dev/null
done
$ST group addmembers Buchhaltung anna,bernd >/dev/null
$ST group addmembers Praktikanten bernd >/dev/null
$ST group addmembers Leitung clara >/dev/null
$ST group addmembers Personal Leitung >/dev/null        # verschachtelt: Leitung in Personal
$ST group addmembers "Domain Admins" dienst >/dev/null  # Dienstkonto, das die ACLs liest
$ST user disable emil >/dev/null                        # gesperrtes Konto

sid() { $ST "$1" show "$2" --attributes=objectSid | sed -n 's/^objectSid: //p'; }
S_BUCH=$(sid group Buchhaltung); S_PRAK=$(sid group Praktikanten)
S_PERS=$(sid group Personal);    S_LEIT=$(sid group Leitung)
S_ANNA=$(sid user anna); S_BERND=$(sid user bernd); S_CLARA=$(sid user clara)
S_EMIL=$(sid user emil)

# --- Ordner mit ACLs (SDDL). Dateien kommen danach über SMB und erben. -----------
LESEN=0x1200a9      # Lesen und Ausführen
AENDERN=0x1301bf
# Immer mit --service: Nur dann gilt "ignore system acls" der Freigabe auch für samba-tool.
# Ohne die Angabe schreibt samba-tool zusätzlich Unix-Rechte (POSIX-ACLs) an die Ordner, und
# Linux sperrt dann den Weg durch einen verschlossenen Ordner, den Windows erlauben würde.
ntacl() {
    local freigabe=${2#"$WURZEL"/}
    $ST ntacl set --service="${freigabe%%/*}" "$1" "$2" >/dev/null
}
D="$WURZEL/daten"
ntacl "O:BAG:DUD:PAI(A;OICI;FA;;;BA)(A;OICI;FA;;;SY)(A;OICI;$LESEN;;;DU)" "$D"
ntacl "O:BAG:DUD:PAI(A;OICI;FA;;;BA)(A;OICI;$LESEN;;;DU)" "$WURZEL/leitung"
ntacl "O:BAG:DUD:PAI(A;OICI;FA;;;BA)(A;OICI;$LESEN;;;DU)" "$WURZEL/masse"
mkdir "$D/Allgemein" "$D/Buchhaltung" "$D/Buchhaltung/Pruefung" "$D/Personal" "$D/Einzelfaelle"
ntacl "O:BAG:DUD:AI(A;OICIID;FA;;;BA)(A;OICIID;FA;;;SY)(A;OICIID;$LESEN;;;DU)" "$D/Allgemein"
ntacl "O:BAG:DUD:AI(A;OICIID;FA;;;BA)(A;OICIID;FA;;;SY)(A;OICIID;$LESEN;;;DU)" "$D/Einzelfaelle"
# Vererbung unterbrochen: nur Buchhaltung
ntacl "O:BAG:DUD:PAI(A;OICI;FA;;;BA)(A;OICI;$AENDERN;;;$S_BUCH)" "$D/Buchhaltung"
# Zusätzlich ein Verweigerungseintrag für Praktikanten, der Rest ist geerbt
ntacl "O:BAG:DUD:AI(D;OICI;$LESEN;;;$S_PRAK)(A;OICIID;FA;;;BA)(A;OICIID;$AENDERN;;;$S_BUCH)" "$D/Buchhaltung/Pruefung"
# Nur Personal; Leitung ist Mitglied von Personal
ntacl "O:BAG:DUD:PAI(A;OICI;FA;;;BA)(A;OICI;$LESEN;;;$S_PERS)" "$D/Personal"

# --- Dateien über SMB anlegen (als Administrator), damit Samba die Vererbung rechnet
TMP=$(mktemp -d)
lege() {  # lege <Freigabe> <Pfad in der Freigabe> <Text>
    printf '%s\n' "$3" > "$TMP/inhalt.txt"
    smbclient "//127.0.0.1/$1" -U "Administrator%$KENNWORT_ADMIN" \
        -c "put $TMP/inhalt.txt \"$2\"" >/dev/null 2>&1
}
lege daten 'Allgemein\Hausordnung.txt'        'Hausordnung: Die Kaffeemaschine wird freitags entkalkt.'
lege daten 'Allgemein\Speiseplan.txt'         'Speiseplan der Kantine: Montag Linseneintopf.'
lege daten 'Buchhaltung\Jahresabschluss.txt'  'Jahresabschluss 2025: Bilanzsumme und Rückstellungen.'
lege daten 'Buchhaltung\Pruefung\Betriebspruefung.txt' 'Betriebsprüfung: Feststellungen des Finanzamts.'
lege daten 'Personal\Gehaltsliste.txt'        'Gehaltsliste Sommer: Bruttogehälter aller Mitarbeitenden.'
lege leitung 'Strategie.txt'                  'Strategie 2027: geplanter Zukauf eines Mitbewerbers.'
# In einem offenen Ordner angelegt und dann in den verschlossenen Ordner Personal
# verschoben: Die Datei behält ihre alten, weiten Rechte.
lege daten 'Allgemein\Umzug.txt'              'Umzug: Liste der Kartons, früher im Ordner Allgemein.'
smbclient //127.0.0.1/daten -U "Administrator%$KENNWORT_ADMIN" \
    -c 'rename Allgemein\Umzug.txt Personal\Umzug.txt' >/dev/null
for name in nur_clara besitzer_bernd jeder angemeldete leere_dacl erst_erlaubt_dann_verweigert \
            nur_schreiben_verweigert nur_attribute generisch_lesen gesperrter_emil ohne_dacl; do
    lege daten "Einzelfaelle\\$name.txt" "Einzelfall $name: Kupferrohr Lieferung."
done
rm -rf "$TMP"

# --- Einzelfälle: ACL direkt an der Datei ----------------------------------------
E="$D/Einzelfaelle"
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;$LESEN;;;$S_CLARA)"                    "$E/nur_clara.txt"
ntacl "O:${S_BERND}G:DUD:PAI(A;;FA;;;BA)"                                  "$E/besitzer_bernd.txt"
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;$LESEN;;;WD)"                          "$E/jeder.txt"
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;$LESEN;;;AU)"                          "$E/angemeldete.txt"
ntacl "O:BAG:DUD:P"                                                         "$E/leere_dacl.txt"
# Nicht kanonische Reihenfolge: Erlauben steht vor Verweigern, der erste Eintrag gewinnt.
# (Samba meldet dabei "malformed ACL", speichert die Windows-ACL aber wie verlangt.)
ntacl "O:BAG:DUD:PAI(A;;$LESEN;;;$S_ANNA)(D;;$LESEN;;;$S_ANNA)(A;;FA;;;BA)" "$E/erst_erlaubt_dann_verweigert.txt" 2>/dev/null
# Verweigert ist nur Schreiben (0x116), Lesen bleibt erlaubt
ntacl "O:BAG:DUD:PAI(D;;0x116;;;$S_PRAK)(A;;FA;;;BA)(A;;$LESEN;;;DU)"      "$E/nur_schreiben_verweigert.txt"
# Erlaubt ist nur Attribute lesen (0x80), nicht der Inhalt
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;0x80;;;DU)"                            "$E/nur_attribute.txt"
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;GR;;;$S_BUCH)"                         "$E/generisch_lesen.txt"
ntacl "O:BAG:DUD:PAI(A;;FA;;;BA)(A;;$LESEN;;;$S_EMIL)"                     "$E/gesperrter_emil.txt"
ntacl "O:BAG:DU"                                                            "$E/ohne_dacl.txt"

# --- Freigaberechte: 'leitung' lässt nur die Gruppe Leitung hinein ----------------
sharesec leitung -R "S-1-5-32-544:ALLOWED/0/FULL,$S_LEIT:ALLOWED/0/READ" >/dev/null

# --- Masse: MASSE Dateien in 50 Ordnern, über SMB angelegt (Standard 5000) --------
MASSE=${MASSE:-5000}
if [ "$MASSE" -gt 0 ]; then
    TMP=$(mktemp -d)
    for n in $(seq 1 "$MASSE"); do
        o="$TMP/Ordner$(( n % 50 ))"; mkdir -p "$o"; echo "Datei $n" > "$o/datei$n.txt"
    done
    (cd "$TMP" && smbclient //127.0.0.1/masse -U "Administrator%$KENNWORT_ADMIN" \
        -c 'prompt off; recurse on; mput *' >/dev/null 2>&1)
    rm -rf "$TMP"
fi

echo "Testumgebung steht: //127.0.0.1/daten und //127.0.0.1/leitung, Domäne FIRMA.TEST"
echo "Benutzer anna, bernd, clara, dora, emil (gesperrt), dienst; Kennwort $KENNWORT"
