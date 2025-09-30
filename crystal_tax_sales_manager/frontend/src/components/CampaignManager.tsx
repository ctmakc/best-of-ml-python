import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Card,
  CardContent,
  CardActions,
  Grid,
  Chip,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  MenuItem,
} from '@mui/material';
import {
  Add as AddIcon,
  Send as SendIcon,
  Edit as EditIcon,
  CheckCircle as CheckCircleIcon,
} from '@mui/icons-material';

interface Campaign {
  id: string;
  name: string;
  subject: string;
  status: 'draft' | 'scheduled' | 'sending' | 'sent';
  target_count: number;
  sent_count?: number;
  open_rate?: number;
  click_rate?: number;
  scheduled_at?: string;
}

const CampaignManager: React.FC = () => {
  const [campaigns, setCampaigns] = useState<Campaign[]>([
    {
      id: '1',
      name: 'Welcome Series',
      subject: 'Добро пожаловать в Crystal.Tax! 💎',
      status: 'sent',
      target_count: 150,
      sent_count: 150,
      open_rate: 45.2,
      click_rate: 12.8,
    },
    {
      id: '2',
      name: 'Product Demo Invitation',
      subject: 'Персональная демонстрация Crystal.Tax',
      status: 'sent',
      target_count: 89,
      sent_count: 89,
      open_rate: 62.5,
      click_rate: 28.3,
    },
    {
      id: '3',
      name: 'Tax Season Reminder',
      subject: 'Готовы к налоговой отчетности?',
      status: 'scheduled',
      target_count: 247,
      scheduled_at: '2024-02-01',
    },
  ]);
  const [openDialog, setOpenDialog] = useState(false);

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: any } = {
      draft: 'default',
      scheduled: 'info',
      sending: 'warning',
      sent: 'success',
    };
    return colors[status] || 'default';
  };

  const getStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      draft: 'Черновик',
      scheduled: 'Запланирована',
      sending: 'Отправляется',
      sent: 'Отправлена',
    };
    return labels[status] || status;
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 700 }}>
          Email кампании
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => setOpenDialog(true)}
        >
          Создать кампанию
        </Button>
      </Box>

      <Grid container spacing={3}>
        {campaigns.map((campaign) => (
          <Grid item xs={12} md={6} lg={4} key={campaign.id}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
                  <Typography variant="h6" sx={{ fontWeight: 600 }}>
                    {campaign.name}
                  </Typography>
                  <Chip
                    label={getStatusLabel(campaign.status)}
                    color={getStatusColor(campaign.status)}
                    size="small"
                  />
                </Box>

                <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
                  {campaign.subject}
                </Typography>

                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="textSecondary">
                      Целевая аудитория:
                    </Typography>
                    <Typography variant="body2" fontWeight={600}>
                      {campaign.target_count} лидов
                    </Typography>
                  </Box>

                  {campaign.sent_count !== undefined && (
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography variant="body2" color="textSecondary">
                        Отправлено:
                      </Typography>
                      <Typography variant="body2" fontWeight={600}>
                        {campaign.sent_count}
                      </Typography>
                    </Box>
                  )}

                  {campaign.open_rate !== undefined && (
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography variant="body2" color="textSecondary">
                        Open Rate:
                      </Typography>
                      <Typography variant="body2" fontWeight={600} color="success.main">
                        {campaign.open_rate}%
                      </Typography>
                    </Box>
                  )}

                  {campaign.click_rate !== undefined && (
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography variant="body2" color="textSecondary">
                        Click Rate:
                      </Typography>
                      <Typography variant="body2" fontWeight={600} color="primary">
                        {campaign.click_rate}%
                      </Typography>
                    </Box>
                  )}

                  {campaign.scheduled_at && (
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography variant="body2" color="textSecondary">
                        Запланирована на:
                      </Typography>
                      <Typography variant="body2" fontWeight={600}>
                        {new Date(campaign.scheduled_at).toLocaleDateString('ru-RU')}
                      </Typography>
                    </Box>
                  )}
                </Box>
              </CardContent>

              <CardActions>
                {campaign.status === 'draft' && (
                  <>
                    <Button size="small" startIcon={<EditIcon />}>
                      Редактировать
                    </Button>
                    <Button size="small" startIcon={<SendIcon />} color="primary">
                      Отправить
                    </Button>
                  </>
                )}
                {campaign.status === 'scheduled' && (
                  <Button size="small" startIcon={<EditIcon />}>
                    Изменить
                  </Button>
                )}
                {campaign.status === 'sent' && (
                  <Button size="small" startIcon={<CheckCircleIcon />} disabled>
                    Отправлена
                  </Button>
                )}
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Create Campaign Dialog */}
      <Dialog open={openDialog} onClose={() => setOpenDialog(false)} maxWidth="md" fullWidth>
        <DialogTitle>Создать новую кампанию</DialogTitle>
        <DialogContent>
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2, mt: 2 }}>
            <TextField label="Название кампании" fullWidth />
            
            <TextField label="Тема письма" fullWidth />

            <TextField
              label="Содержание письма"
              fullWidth
              multiline
              rows={6}
              placeholder="Введите текст письма..."
            />

            <TextField
              select
              label="Целевая аудитория"
              fullWidth
              defaultValue="all"
            >
              <MenuItem value="all">Все лиды</MenuItem>
              <MenuItem value="new">Новые лиды</MenuItem>
              <MenuItem value="qualified">Квалифицированные</MenuItem>
              <MenuItem value="high_score">Высокий score (80+)</MenuItem>
              <MenuItem value="no_contact">Без контакта 7+ дней</MenuItem>
            </TextField>

            <TextField
              label="Дата отправки"
              type="datetime-local"
              fullWidth
              InputLabelProps={{
                shrink: true,
              }}
            />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpenDialog(false)}>Отмена</Button>
          <Button variant="outlined">Сохранить черновик</Button>
          <Button variant="contained">Запланировать отправку</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default CampaignManager;
