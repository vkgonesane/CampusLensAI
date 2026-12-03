import { useEffect, useState } from "react";
import {
  ActivityIndicator,
  Button,
  FlatList,
  Pressable,
  Text,
  View,
} from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";

import { Badge } from "../../components/Badge";
import { getSignals } from "../../api/signals.api";
import { CampusSignal } from "../../types/signal.types";
import { StudentStackParamList } from "../../navigation/StudentNavigator";
import { useAuth } from "../../hooks/useAuth";

type Props = NativeStackScreenProps<StudentStackParamList, "SignalList">;

export default function SignalListScreen({ navigation }: Props) {
  const { user } = useAuth();

  const [signals, setSignals] = useState<CampusSignal[]>([]);
  const [loading, setLoading] = useState(true);

  async function loadSignals() {
    try {
      setLoading(true);

      const response = await getSignals();

      const ownSignals = response.results.filter(
        (signal) => signal.created_by === user?.id
      );

      setSignals(ownSignals);
    } catch (error) {
      console.log("SIGNALS ERROR:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadSignals();
  }, [user?.id]);

  if (loading) {
    return (
      <View
        style={{
          flex: 1,
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <ActivityIndicator size="large" />
        <Text>Loading your signals...</Text>
      </View>
    );
  }

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <View style={{ marginBottom: 16 }}>
        <Button title="Refresh My Signals" onPress={loadSignals} />
      </View>

      <FlatList
        data={signals}
        keyExtractor={(item) => item.id.toString()}
        contentContainerStyle={{ paddingTop: 16 }}
        renderItem={({ item }) => (
          <Pressable
            onPress={() =>
              navigation.navigate("SignalDetail", {
                signalId: item.id,
              })
            }
            style={{
              padding: 16,
              marginBottom: 12,
              borderWidth: 1,
              borderColor: "#CBD5E1",
              borderRadius: 12,
              backgroundColor: "white",
            }}
          >
            <Text
              style={{
                fontSize: 18,
                fontWeight: "700",
                marginBottom: 8,
              }}
            >
              #{item.id} {item.title}
            </Text>

            <View
              style={{
                flexDirection: "row",
                gap: 8,
                marginBottom: 10,
              }}
            >
              <Badge label={item.status} variant={item.status} />

              {item.priority ? (
                <Badge label={item.priority} variant={item.priority} />
              ) : null}
            </View>

            <Text>Department: {item.department || "N/A"}</Text>
            <Text>Location: {item.location_name || "N/A"}</Text>
          </Pressable>
        )}
        ListEmptyComponent={
          <Text
            style={{
              marginTop: 24,
              textAlign: "center",
            }}
          >
            You have not created any signals yet.
          </Text>
        }
      />
    </View>
  );
}