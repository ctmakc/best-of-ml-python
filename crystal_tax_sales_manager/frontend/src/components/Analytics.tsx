import React from 'react';
import { Box, Typography, Paper, Grid } from '@mui/material';
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';

const Analytics: React.FC = () => {
  const conversionData = [
    { stage: 'Посетители', count: 1250, rate: 100 },
    { stage: 'Лиды', count: 450, rate: 36 },
    { stage: 'Квалифицированные', count: 180, rate: 40 },
    { stage: 'Демо', count: 95, rate: 52.8 },
    { stage: 'Предложение', count: 62, rate: 65.3 },
    { stage: 'Сделка', count: 38, rate: 61.3 },
  ];

  const weeklyActivity = [
    { day: 'Пн', emails: 45, calls: 23, meetings: 8 },
    { day: 'Вт', emails: 52, calls: 28, meetings: 12 },
    { day: 'Ср', emails: 48, calls: 31, meetings: 10 },
    { day: 'Чт', emails: 61, calls: 25, meetings: 15 },
    { day: 'Пт', emails: 55, calls: 22, meetings: 9 },
    { day: 'Сб', emails: 12, calls: 5, meetings: 2 },
    { day: 'Вс', emails: 8, calls: 3, meetings: 1 },
  ];

  const responseTimeData = [
    { hour: '9:00', avgTime: 1.2 },
    { hour: '10:00', avgTime: 0.8 },
    { hour: '11:00', avgTime: 1.5 },
    { hour: '12:00', avgTime: 2.3 },
    { hour: '13:00', avgTime: 3.1 },
    { hour: '14:00', avgTime: 1.8 },
    { hour: '15:00', avgTime: 1.4 },
    { hour: '16:00', avgTime: 1.9 },
    { hour: '17:00', avgTime: 2.5 },
    { hour: '18:00', avgTime: 3.2 },
  ];

  const dealSizeDistribution = [
    { range: '0-10k', count: 12 },
    { range: '10-25k', count: 28 },
    { range: '25-50k', count: 35 },
    { range: '50-100k', count: 18 },
    { range: '100k+', count: 7 },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ fontWeight: 700, mb: 3 }}>
        Расширенная аналитика
      </Typography>

      <Grid container spacing={3}>
        {/* Conversion Funnel */}
        <Grid item xs={12} lg={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Воронка конверсии
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={conversionData} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis type="number" />
                <YAxis type="category" dataKey="stage" width={120} />
                <Tooltip />
                <Bar dataKey="count" fill="#6366f1" name="Количество" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Weekly Activity */}
        <Grid item xs={12} lg={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Активность по дням недели
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={weeklyActivity}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="emails" fill="#6366f1" name="Emails" />
                <Bar dataKey="calls" fill="#8b5cf6" name="Звонки" />
                <Bar dataKey="meetings" fill="#ec4899" name="Встречи" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Response Time */}
        <Grid item xs={12} lg={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Среднее время ответа (часы)
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={responseTimeData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="hour" />
                <YAxis />
                <Tooltip />
                <Area
                  type="monotone"
                  dataKey="avgTime"
                  stroke="#6366f1"
                  fill="#6366f1"
                  fillOpacity={0.6}
                  name="Время ответа"
                />
              </AreaChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Deal Size Distribution */}
        <Grid item xs={12} lg={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Распределение сделок по размеру
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={dealSizeDistribution}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="range" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" fill="#10b981" name="Количество сделок" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Key Insights */}
        <Grid item xs={12}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Ключевые инсайты
            </Typography>
            <Grid container spacing={2}>
              <Grid item xs={12} md={4}>
                <Box sx={{ p: 2, bgcolor: '#f0fdf4', borderRadius: 2 }}>
                  <Typography variant="h4" color="success.main" sx={{ fontWeight: 700 }}>
                    📈 +28%
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    Увеличение квалифицированных лидов за последний месяц
                  </Typography>
                </Box>
              </Grid>
              <Grid item xs={12} md={4}>
                <Box sx={{ p: 2, bgcolor: '#fef3c7', borderRadius: 2 }}>
                  <Typography variant="h4" color="warning.main" sx={{ fontWeight: 700 }}>
                    2.1ч
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    Среднее время первого ответа на запрос клиента
                  </Typography>
                </Box>
              </Grid>
              <Grid item xs={12} md={4}>
                <Box sx={{ p: 2, bgcolor: '#ede9fe', borderRadius: 2 }}>
                  <Typography variant="h4" color="secondary.main" sx={{ fontWeight: 700 }}>
                    65%
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    Конверсия из демонстрации в предложение
                  </Typography>
                </Box>
              </Grid>
            </Grid>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Analytics;
