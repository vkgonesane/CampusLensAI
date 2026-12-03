import { useEffect, useState } from "react";
import {
  ActivityIndicator,
  Alert,
  Button,
  Image,
  ScrollView,
  Text,
  TextInput,
  View,
} from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";

import { Badge } from "../../components/Badge";
import {
  getAttachmentUrl,
  getSignalAttachments,
  SignalAttachment,
} from "../../api/attachments.api";
import {
  getSignalActivity,
  SignalActivity,
} from "../../api/activity.api";
import {
  createSignalComment,
  getSignalComments,
  SignalComment,
} from "../../api/comments.api";
import { reopenSignal } from "../../api/reopen.api";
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

function formatAction(action: string) {
  return action.replaceAll("_", " ").toUpperCase();
}

export default function SignalDetailScreen({ route }: Props) {
  const { signalId } = route.params;

  const [signal, setSignal] = useState<CampusSignal | null>(null);
  const [attachments, setAttachments] = useState<SignalAttachment[]>([]);
  const [activities, setActivities] = useState<SignalActivity[]>([]);
  const [comments, setComments] = useState<SignalComment[]>([]);
  const [commentText, setCommentText] = useState("");
  const [postingComment, setPostingComment] = useState(false);
  const [reopening, setReopening] = useState(false);
  const [loading, setLoading] = useState(true);

  async function loadSignal() {
    try {
      setLoading(true);

      const [signalData, attachmentData, activityData, commentData] =
        await Promise.all([
          getSignalById(signalId),
          getSignalAttachments(signalId),
          getSignalActivity(signalId),
          getSignalComments(signalId),
        ]);

      setSignal(signalData);
      setAttachments(attachmentData);
      setActivities(activityData);
      setComments(commentData);
    } catch (error) {
      console.log("SIGNAL DETAIL ERROR:", error);
    } finally {
      setLoading(false);
    }
  }

  async function handlePostComment() {
    if (!commentText.trim()) {
      Alert.alert("Missing comment", "Please write a comment first.");
      return;
    }

    try {
      setPostingComment(true);

      const newComment = await createSignalComment(signalId, {
        comment: commentText.trim(),
      });

      setComments((current) => [...current, newComment]);
      setCommentText("");
    } catch (error: any) {
      console.log("COMMENT ERROR:", error?.response?.data || error);
      Alert.alert("Error", "Could not post comment.");
    } finally {
      setPostingComment(false);
    }
  }

  async function handleReopenSignal() {
    try {
      setReopening(true);

      const updatedSignal = await reopenSignal(signalId, {
        reason: "Issue is still not fixed",
      });

      setSignal(updatedSignal);

      Alert.alert(
        "Signal Reopened",
        "The signal has been reopened successfully."
      );

      await loadSignal();
    } catch (error: any) {
      console.log("REOPEN ERROR:", error?.response?.data || error);
      Alert.alert("Error", "Could not reopen the signal.");
    } finally {
      setReopening(false);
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

        {signal.status === "closed" && (
          <View style={{ marginTop: 16 }}>
            <Button
              title={reopening ? "Reopening..." : "Reopen Signal"}
              onPress={handleReopenSignal}
              disabled={reopening}
            />
          </View>
        )}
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
          Attachments
        </Text>

        {attachments.length === 0 ? (
          <Text>No attachments uploaded.</Text>
        ) : (
          <View style={{ gap: 12 }}>
            {attachments.map((attachment) => (
              <View key={attachment.id}>
                <Image
                  source={{ uri: getAttachmentUrl(attachment.file_path) }}
                  style={{
                    width: "100%",
                    height: 220,
                    borderRadius: 12,
                    backgroundColor: "#E2E8F0",
                  }}
                  resizeMode="cover"
                />

                <Text style={{ marginTop: 6, color: "#475569" }}>
                  {attachment.original_filename}
                </Text>
              </View>
            ))}
          </View>
        )}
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
          Activity Timeline
        </Text>

        {activities.length === 0 ? (
          <Text>No activity found.</Text>
        ) : (
          activities.map((activity) => (
            <View
              key={activity.id}
              style={{
                marginBottom: 16,
                paddingBottom: 12,
                borderBottomWidth: 1,
                borderBottomColor: "#E2E8F0",
              }}
            >
              <Text
                style={{
                  fontWeight: "700",
                  fontSize: 16,
                  marginBottom: 4,
                }}
              >
                {formatAction(activity.action)}
              </Text>

              {activity.note ? (
                <Text style={{ marginBottom: 4 }}>{activity.note}</Text>
              ) : null}

              {activity.from_status || activity.to_status ? (
                <Text style={{ marginBottom: 4 }}>
                  {activity.from_status || "N/A"} →{" "}
                  {activity.to_status || "N/A"}
                </Text>
              ) : null}

              <Text style={{ color: "#64748B", fontSize: 12 }}>
                {new Date(activity.created_at).toLocaleString()}
              </Text>
            </View>
          ))
        )}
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
          Comments
        </Text>

        {comments.length === 0 ? (
          <Text style={{ marginBottom: 12 }}>No comments yet.</Text>
        ) : (
          <View style={{ gap: 12, marginBottom: 16 }}>
            {comments.map((comment) => (
              <View
                key={comment.id}
                style={{
                  padding: 12,
                  borderRadius: 10,
                  backgroundColor: "#F8FAFC",
                  borderWidth: 1,
                  borderColor: "#E2E8F0",
                }}
              >
                <Text>{comment.comment}</Text>

                <Text
                  style={{
                    marginTop: 6,
                    color: "#64748B",
                    fontSize: 12,
                  }}
                >
                  {new Date(comment.created_at).toLocaleString()}
                </Text>
              </View>
            ))}
          </View>
        )}

        <TextInput
          placeholder="Write a comment..."
          value={commentText}
          onChangeText={setCommentText}
          multiline
          style={{
            borderWidth: 1,
            borderColor: "#CBD5E1",
            borderRadius: 8,
            padding: 12,
            minHeight: 80,
            marginBottom: 12,
          }}
        />

        <Button
          title={postingComment ? "Posting..." : "Post Comment"}
          onPress={handlePostComment}
          disabled={postingComment}
        />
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