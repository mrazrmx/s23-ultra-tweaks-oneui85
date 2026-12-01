// SPDX-License-Identifier: GPL-2.0
#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/version.h>
#include <linux/init.h>
#include <linux/netdevice.h>

#include "core.h"
#include "mac80211.h"
#include "wonder_log.h"
#include "include/wonder/wondertap.h"
#include "wondertap_internal.h"

module_param(physical_name, charp, 0444);
MODULE_PARM_DESC(physical_name, "Interface name to use (e.g., wlan0, radiotap0, ...)");

#define WONDER_MAX_COMPAT_VERSIONS 4
static int wonder_ver_match_table[WONDER_VERSION_MAX][WONDER_MAX_COMPAT_VERSIONS] = {
	{ WONDER_VERSION_1_0, -1 },
	{ WONDER_VERSION_1_1, -1 },
	{ WONDER_VERSION_1_2, -1 },
	{ WONDER_VERSION_1_3, -1 },
	{ WONDER_VERSION_1_4, -1 },
	{ WONDER_VERSION_1_4_1, WONDER_VERSION_1_4, -1 },
	{ WONDER_VERSION_1_5, WONDER_VERSION_1_4, WONDER_VERSION_1_4_1, -1 },
};

static bool wonder_ver_can_support(enum wondertap_ver slave, enum wondertap_ver master)
{
	int i;
	if (master < 0 || master >= WONDER_VERSION_MAX)
		return false;
	if (slave < 0 || slave >= WONDER_VERSION_MAX)
		return false;
	for (i = 0; i < WONDER_MAX_COMPAT_VERSIONS; i++) {
		if (wonder_ver_match_table[master][i] == -1)
			break;
		if (wonder_ver_match_table[master][i] == slave)
			return true;
	}
	return false;
}

extern const void *qca_s23_wonder_priv;
static struct wonder_data *s23_wonder;

static int __init wonder_s23_init(void)
{
	const struct wondertap_priv *wlan_priv = qca_s23_wonder_priv;
	struct wondertap_data *wondertap;

	if (!wlan_priv || !wlan_priv->wonder_ops) {
		pr_err("wonder: Wondertap provider not registered (is the patched Wi-Fi driver up?)\n");
		return -ENODEV;
	}
	s23_wonder = wonder_mac80211_init();
	if (!s23_wonder)
		return -ENODEV;
	wondertap = &s23_wonder->wondertap_data;
	wondertap->ver = WONDER_VERSION_1_5;
	if (!wonder_ver_can_support(wlan_priv->ver, wondertap->ver)) {
		pr_err("wonder: wondertap interface version mismatch(%d,%d)\n", wlan_priv->ver, wondertap->ver);
		wonder_mac80211_exit();
		s23_wonder = NULL;
		return -EINVAL;
	}
	wondertap_register_ops(wlan_priv->wonder_ops);
	wondertap->wonder_ops = wlan_priv->wonder_ops;
	pr_info("wonder: connected to wlan ver %d (wonder ver %d)\n", wlan_priv->ver, wondertap->ver);
	return wonder_debugfs_init(s23_wonder);
}

static void __exit wonder_s23_exit(void)
{
	if (!s23_wonder)
		return;
	wondertap_unregister_ops(s23_wonder->wondertap_data.wonder_ops);
	wonder_debugfs_exit();
	wonder_mac80211_exit();
}
module_init(wonder_s23_init);
module_exit(wonder_s23_exit);

MODULE_DESCRIPTION("Google Wonder Virtual mac80211 Driver");
MODULE_LICENSE("GPL");
MODULE_AUTHOR("Google Android WiFi Team");
