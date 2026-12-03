import { useEffect, useState } from "react";
import { ActivityIndicator, Button, Text, View } from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";

import { getSignals } from "../../api/signals.api";
import { CampusSignal } from "../../types/signal.types";
import { useAuth } from "../../hooks/useAuth";
import { StudentStackParamList } from "../../navigation/StudentNavigator";

type Props = NativeStackScreenProps<StudentStackParamList, "StudentHome">;

function StatCard({ label, value }: { label: string; value: number }) {
  return (
    <View
      style={{
        flex: 1,
        minWidth: 140,
        padding: 16,
        borderRadius: 12,
        backgroundColor: "white",
        borderWidth: 1,
        borderColor: "#CBD5E1",
      }}
    >
      <Text style={{ fontSize: 28, fontWeight: "700" }}>{value}</Text>
      <Text style={{ color: "#475569", marginTop: 4 }}>{label}</Text>
    </View>
  );
}

export default function StudentHomeScreen({ navigation }: Props) {
  const { user, logout } = useAuth();

  const [signals, setSignals] = useState<CampusSignal[]>([]);
  const [loading, setLoading] = useState(true);

  async function loadDashboard() {
    try {
      setLoading(true);

      const response = await getSignals();

      const ownSignals = response.results.filter(
        (signal) => signal.created_by === user?.id
      );

      setSignals(ownSignals);
    } catch (error) {
      console.log("DASHBOARD SIGNALS ERROR:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadDashboard();
  }, [user?.id]);

  const totalSignals = signals.length;

  const openSignals = signals.filter(
    (signal) => signal.status !== "closed"
  ).length;

  const closedSignals = signals.filter(
    (signal) => signal.status === "closed"
  ).length;

  const highPrioritySignals = signals.filter(
    (signal) => signal.priority === "high"
  ).length;

  return (
    <View
      style={{
        flex: 1,
        padding: 24,
        gap: 16,
        backgroundColor: "#F8FAFC",
      }}
    >
      <Text style={{ fontSize: 32, fontWeight: "700" }}>
        CampusLensAI
      </Text>

      <Text>Welcome {user?.full_name || user?.email}</Text>
      <Text>Role: {user?.role}</Text>

      {loading ? (
        <View style={{ paddingVertical: 24 }}>
          <ActivityIndicator size="large" />

          <Text style={{ textAlign: "center", marginTop: 8 }}>
            Loading dashboard...
          </Text>
        </View>
      ) : (
        <View style={{ gap: 12 }}>
          <View style={{ flexDirection: "row", gap: 12, flexWrap: "wrap" }}>
            <StatCard label="My Signals" value={totalSignals} />
            <StatCard label="Open Signals" value={openSignals} />
          </View>

          <View style={{ flexDirection: "row", gap: 12, flexWrap: "wrap" }}>
            <StatCard label="Closed Signals" value={closedSignals} />
            <StatCard label="High Priority" value={highPrioritySignals} />
          </View>
        </View>
      )}

      <Button
        title="Create Signal"
        onPress={() => navigation.navigate("CreateSignal")}
      />

      <Button
        title="My Signals"
        onPress={() => navigation.navigate("SignalList")}
      />

      <Button title="Refresh Dashboard" onPress={loadDashboard} />

      <Button title="Logout" onPress={logout} />
    </View>
  );
}