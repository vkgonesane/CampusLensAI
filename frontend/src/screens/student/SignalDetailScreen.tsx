import { useEffect, useState } from "react";
import {
  ActivityIndicator,
  ScrollView,
  Text,
  View,
} from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";

import { Badge } from "../../components/Badge";
import { getSignalById } from "../../api/signals.api";
import { CampusSignal } from "../../types/signal.types";
import { StudentStackParamList } from "../../navigation/StudentNavigator";

type Props = NativeStackScreenProps<StudentStackParamList, "SignalDetail">;

function InfoRow({
  label,
  value,
}: {
  label: string;
  value?: string | number | boolean | null;
}) {
  return (
    <View style={{ marginBottom: 10 }}>
      <Text style={{ fontWeight: "700" }}>{label}</Text>
      <Text>
        {value === null || value === undefined || value === ""
          ? "N/A"
          : String(value)}
      </Text>
    </View>
  );
}

export default function SignalDetailScreen({ route }: Props) {
  const { signalId } = route.params;

  const [signal, setSignal] = useState<CampusSignal | null>(null);
  const [loading, setLoading] = useState(true);

  async function loadSignal() {
    try {
      setLoading(true);
      const data = await getSignalById(signalId);
      setSignal(data);
    } catch (error) {
      console.log("SIGNAL DETAIL ERROR:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadSignal();
  }, [signalId]);

  if (loading) {
    return (
      <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
        <ActivityIndicator size="large" />
        <Text>Loading signal...</Text>
      </View>
    );
  }

  if (!signal) {
    return (
      <View style={{ flex: 1, padding: 24 }}>
        <Text>Signal not found.</Text>
      </View>
    );
  }

  return (
    <ScrollView contentContainerStyle={{ padding: 24, gap: 16 }}>
      <View
        style={{
          padding: 16,
          borderWidth: 1,
          borderColor: "#CBD5E1",
          borderRadius: 12,
          backgroundColor: "white",
        }}
      >
        <Text style={{ fontSize: 26, fontWeight: "700", marginBottom: 8 }}>
          #{signal.id} {signal.title}
        </Text>

        <Text style={{ fontSize: 16, marginBottom: 16 }}>
          {signal.description}
        </Text>

        <View style={{ flexDirection: "row", gap: 8, marginBottom: 16 }}>
          <Badge label={signal.status} variant={signal.status} />
          {signal.priority ? (
            <Badge label={signal.priority} variant={signal.priority} />
          ) : null}
        </View>

        <InfoRow label="Category" value={signal.category} />
        <InfoRow label="Department" value={signal.department} />
        <InfoRow
          label="Suggested Department"
          value={signal.suggested_department}
        />
        <InfoRow label="Location" value={signal.location_name} />
      </View>

      <View
        style={{
          padding: 16,
          borderWidth: 1,
          borderColor: "#CBD5E1",
          borderRadius: 12,
          backgroundColor: "white",
        }}
      >
        <Text style={{ fontSize: 22, fontWeight: "700", marginBottom: 12 }}>
          AI Insights
        </Text>

        <InfoRow label="AI Category" value={signal.ai_category} />
        <InfoRow label="AI Sentiment" value={signal.ai_sentiment} />
        <InfoRow label="AI Priority" value={signal.ai_priority} />
        <InfoRow label="AI Summary" value={signal.ai_summary} />
        <InfoRow label="Duplicate Score" value={signal.duplicate_score} />
        <InfoRow label="Hotspot Score" value={signal.hotspot_score} />
      </View>

      <View
        style={{
          padding: 16,
          borderWidth: 1,
          borderColor: "#CBD5E1",
          borderRadius: 12,
          backgroundColor: "white",
        }}
      >
        <Text style={{ fontSize: 22, fontWeight: "700", marginBottom: 12 }}>
          SLA
        </Text>

        <InfoRow label="SLA Due At" value={signal.sla_due_at} />
        <InfoRow
          label="SLA Breached"
          value={signal.sla_breached ? "Yes" : "No"}
        />
        <InfoRow label="Escalated At" value={signal.escalated_at} />
      </View>
    </ScrollView>
  );
}